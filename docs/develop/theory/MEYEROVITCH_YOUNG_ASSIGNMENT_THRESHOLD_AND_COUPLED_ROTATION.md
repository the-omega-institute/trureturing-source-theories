# Assignment bounds and coupled rotation in a primitive graph game

Publication draft · 28 November 2026

## 1. Abstract and scope

For the offline graph game of Meyerovitch and Young, we identify an exact threshold problem when Bob has a complete three-vertex graph. Equality at the maximum cycle mean of minimum assignment weights is equivalent to arbitrarily long walks of bounded affine permutations with closed difference guards. Every finite system of these guarded maps can in turn be realized at its computed assignment bound by a primitive graph game. An explicit two-phase example over $\mathbb Q(\sqrt 2)$ has value zero precisely for $h\ge 0$. At $h=-\varepsilon$ we give an explicit lower bound on the loss of order $\varepsilon^2/\log(1/\varepsilon)$ as $\varepsilon\downarrow0$ and an upper bound of $\varepsilon^2/4$. The family excludes a uniform finite piecewise-affine cycle-mean representation of the whole value profile. At $h=1$ its reachable tight graph, sampled at one phase and labelled by the coordinate advanced, is the directed quadrant grid, which excludes a finite-track first-order presentation over a word with decidable monadic second-order theory.

We use the offline maximin value from [1, equation (6)]. At the assignment bound the algorithmic frontier is deciding unbounded survival for the two projective coordinates with closed difference guards. The general exact computation and field-membership questions of [1, Question 6.1] remain open.

## 2. The offline game and the assignment bound

**Definition 2.1 (Endpoint scores).** Let $K=\mathbb Q(\sqrt 2)$. Alice uses a finite primitive directed multigraph, where primitivity means that some power of the adjacency matrix is strictly positive. Bob has vertices $0,1,2$ and all nine directed transitions, including loops. For an Alice edge $e$, let $M_e(i,j)\in K$ be the cost of Bob's edge $i\to j$, minimized over parallel Bob edges if present. Alice first chooses an entire legal walk $w=e_1\cdots e_n$. Bob then minimizes the sum of costs over his walks of length $n$ with both endpoints free. Accordingly, for a score vector $A$ and the word $w$, put

$$
\begin{aligned}
 F_e(A)_j &= \min_i \bigl(A_i+M_e(i,j)\bigr),&
 F_w &= F_{e_n}\circ\cdots\circ F_{e_1},\\
 W(w) &= \min_j F_w(0,0,0)_j,&
 V &= \lim_{n\to\infty}\frac{1}{n}\max_{|w|=n}W(w).
\end{aligned}
$$

The recurrence follows by splitting off the last Bob edge. The initial vector is exactly $(0,0,0)$ because all Bob starts are allowed. For legal concatenations, $W(uv)\ge W(u)+W(v)$ by splitting Bob's walk. Choose $r$ such that Alice can connect every ordered pair of vertices in exactly $r$ steps, and let $C$ bound the absolute costs. Repeating an optimal length-$n$ word with these connectors gives a lower limit at least $(\max_{|w|=n}W(w)-rC)/(n+r)$. A fixed-length initial connector accommodates a prescribed Alice start, and bounded padding for each fixed $n$ accommodates all sufficiently large total lengths. Taking $n$ along an upper-limit subsequence proves existence of the displayed limit and independence from the Alice start.

Write $b(A)$ and $m(A)$ for the mean and minimum of the scores. Projective coordinates are $z_j=A_j-A_0$, with $z_0=0$. Let $B$ be the largest absolute difference between two entries in the same row of any edge matrix. Comparing two column minima using a row minimizing one of them gives $\operatorname{osc}F_e(A)\le B$. The compact set

$$
 D=\{z_0=0,\ \max_j z_j-\min_j z_j\le B\}
$$

is therefore invariant for the normalized updates and contains zero. The maps $F_e$ are monotone and commute with addition of a constant vector. Consequently, changing any word's input from $A$ to $A'$ changes its terminal minimum by at most $\|A-A'\|_\infty$.

**Theorem 2.2 (Two-way reduction at the computed assignment bound).** Give each Alice edge the weight

$$
 g(e)=\frac13\min_{\sigma\in S_3}\sum_{j=0}^2M_e(\sigma(j),j),
$$

and let $\lambda$ be the maximum Alice cycle mean for these weights. Then $V\le\lambda$. Equality holds exactly when the guarded system described below admits walks of arbitrarily large length from projective inputs in $D$. Its updates are projective coordinate permutations followed by translations, with closed guards given by coordinate differences over $K$. Conversely, any finite system of such updates with bounded closed difference guards over $K$ can be realized with primitive Alice, complete three-vertex Bob and computed assignment bound $\lambda=0$. The realization has $V=0$ exactly when the given guarded system admits walks of arbitrarily large length.

**Proof.** Choose a minimizing permutation $\sigma_e$ for each edge $e$. Its three candidates bound $b(F_e(A))-b(A)$ above by $g(e)$. For $e:v\to u$, there is a vertex potential $H$ such that $g(e)\le\lambda+H(v)-H(u)$. Take $H(v)$ to be the maximum of the weights of walks starting at $v$, including the empty walk, with edge weights $g-\lambda$. Removing nonpositive cycles shows that this is a finite maximum and gives the inequality. Thus

$$
 L_e(z)=\lambda+H(v)-H(u)-\bigl[b(F_e(z))-b(z)\bigr]\ge 0 .
$$

The loss vanishes exactly when the edge inequality is an equality and all three designated candidates achieve their column minima. Indeed, the loss is the potential slack plus one third of the sum of their nonnegative deficits. With $d_j=M_e(\sigma_e(j),j)$, the guards and the update on such an edge are

$$
\begin{aligned}
 z_{\sigma_e(j)}-z_i &\le M_e(i,j)-d_j
       &&(i\ne\sigma_e(j)),\\
 z'_j &= z_{\sigma_e(j)}-z_{\sigma_e(0)}+d_j-d_0 .
\end{aligned}
$$

These weak inequalities retain ties and lower-dimensional guards. Any chosen minimum assignment gives the same tight set on a potential-tight edge and the same physical update there.

Telescoping losses gives $V\le\lambda$. For a tight walk of length $n$ from $z\in D$, the virtual terminal mean is $b(z)+n\lambda+H(v)-H(u)$. The bound on terminal spread and the uniform input comparison give $W(w)\ge n\lambda-3B-\operatorname{osc}H$ for the same word from zero. This proves equality if tight lengths are unbounded. If some length $N$ has no tight walk in $D$, the total loss has a positive minimum $\Delta$ over the finitely many legal length-$N$ words and their inputs in $D$, by compactness and continuity. Splitting actual words into $N$-blocks gives $V\le\lambda-\Delta/N$. At a prescribed $N$, $\Delta$ can be computed exactly by linear optimization over $K$ on the finitely many closed affine cells of each composition.

For the converse, write an edge's guard as $z_k-z_i\le c_{ik}$ for $i\ne k$, supplying redundant finite bounds where needed. Any phase domains specified by difference bounds can be imposed at the source and pulled back from the target. If the prescribed update is $z'_j=z_{\sigma(j)}-z_{\sigma(0)}+\eta_j$ with $\eta_0=0$, set $d_j=\eta_j-b(\eta)$. Use the complete matrix with $M(\sigma(j),j)=d_j$ and $M(i,j)=d_j+c_{i,\sigma(j)}$ otherwise. The designated candidates sum to the input sum. The mean increment is therefore nonpositive everywhere, and it is zero exactly on the specified guard, where the update is the prescribed one.

Add a dummy Alice phase with a self-loop whose three matrix rows are all $(-1/3,2/3,-1/3)$. Add distinct edges of constant matrix $-1$ as needed for positive adjacency, for example between all ordered pairs of phases. Each of these connecting edges loses at least one unit of mean because its output is the input minimum minus one in every column. Every assignment weight is nonpositive and the dummy self-loop has assignment weight zero, so the computed maximum cycle mean is exactly zero. The dummy loop is tight exactly at $x=y=0$, where $x=z_1$ and $y=z_2$, since its mean output is the input minimum. Its output differences are $(1,0)$, so a tight walk through the dummy phase has length at most one. The original guarded walks and the tight walks of the realization have unbounded lengths simultaneously. Any guarded walk beginning outside the realization's $D$ enters it after one step, which can be discarded for this equivalence. The forward argument, with $H=0$, now gives the claimed comparison from the physical zero start. $\square$

**Remark 2.3 (Exact finite-horizon witnesses).** The six permutations can be carried in finite control. Along a fixed word, pulling back all guards and the initial condition $z\in D$ gives a finite system of ordinary difference inequalities on the original three coordinates. A single common denominator for all guards and offsets puts their constants in $\mathbb Z+\sqrt 2\,\mathbb Z$. If the system is feasible, it has no negative directed cycle in its difference-constraint graph. Shortest distances from a new source with zero arcs to every vertex, followed by subtraction of the distance to vertex $0$, therefore give a witness in that lattice. Thus on each finite horizon the real existential input can also be taken in the scaled lattice. Each of the two bounded differences $a+b\sqrt2$ can be encoded by its bounded integer floor and the integer $b$, since $a=\lfloor a+b\sqrt2\rfloor-\lfloor b\sqrt2\rfloor$. These witnesses have the finite-horizon, arbitrary-input quantifier in Theorem 2.2.

## 3. A primitive family with an exact closed threshold

**Definition 3.1 (The coupled rotation family).** Let $\theta=\sqrt2-1$ and $h\in K$. Alice has phases $A,B$, four edges $X_\delta,Y_\delta:A\to B$ for $\delta\in\{\theta,\theta-1\}$, one return $R:B\to A$, and a loop at $A$. The adjacency square is positive. Bob has the complete three-vertex graph of Definition 2.1. Write $x=z_1,y=z_2$. For $X_\delta$ let $a_\delta=\max(0,-\delta)$ and $b_\delta=\min(1,1-\delta)$. Define the matrix by

$$
 M_{X_\delta}(i,j)=c_{ij}+d_j,\qquad
 (c_{ij})=\begin{pmatrix}
 0&b_\delta&1\\
 -a_\delta&0&1\\
 0&h&0
 \end{pmatrix},\qquad
 d=\frac13(-\delta,2\delta,-\delta).
$$

For $Y_\delta$ interchange indices $1$ and $2$ in rows and columns. Set

$$
 M_R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},
 \qquad M_{\mathrm{loop}}(i,j)=-1 .
$$

All entries are affine in $h$ over $K$. The diagonal sums of the four moves and the return are zero, and the loop loses at least one unit of mean. We call an edge tight when its mean increment is zero. The tight guard for $X_\delta$ is

$$
 0\le x,y\le 1,\qquad 0\le x+\delta\le1,\qquad x-y\le h .
$$

Its update is $(x,y)\mapsto(x+\delta,y)$. For $Y_\delta$ exchange the coordinates. The return is tight on $[0,1]^2$ and acts there as the identity. These claims follow by requiring the diagonal candidate to minimize each column. In particular the two $X$ moves have distinct source-$0$ cost differences $M(0,1)-M(0,0)$, equal to $1$ for $\delta=\theta$ and $\theta$ for $\delta=\theta-1$.

**Theorem 3.2 (Closed threshold and loss bracket).** The value of Definition 3.1 satisfies $V(h)=0$ for $h\ge0$ and $V(h)<0$ for $h<0$. For $0<\varepsilon\le1$ with $\varepsilon\in K$, put

$$
 N(\varepsilon)=\left\lceil
 \frac{120(1+\log(10/\varepsilon))}{\varepsilon}
 \right\rceil .
$$

Then

$$
 \frac{\varepsilon}{12N(\varepsilon)}
 \ \le\ -V(-\varepsilon)\ \le\ \frac{\varepsilon^2}{4}.
$$

For each $h>0$, there is a tight trajectory from the physical zero start whose projective omega-limit set contains a nonempty open rectangle. Adding any $\tau\in K$ to every edge-pair cost gives the closed comparison $V_{\rm shifted}(h)\ge\tau$ exactly for $h\ge0$.

**Proof.** Start from zero at phase $A$. At each visit to $A$, advance a smaller coordinate by $\theta$ modulo one, choosing either coordinate on ties and using the representative in $[0,1)$. Take $R$ after each move. For $h\ge0$ this always uses tight edges, and with mean zero the terminal minimum is at least $-2/3$. From phase $B$ one can first take the return at zero. This gives $V(h)=0$ throughout the closed half-line.

On this schedule the maximum of the coordinates is nondecreasing because only a smaller coordinate moves. At least one coordinate advances infinitely often and has a dense irrational rotation orbit, so the maximum tends to 1. For $h>0$ put $a=\min(h,1)/2$ and $J=(1-a,1)$. After the maximum enters $J$, the other coordinate enters in finitely many moves by rotating while the maximum is held fixed, unless both are already in $J$. With a coordinate parked in $J$, the other coordinate can rotate for arbitrarily many steps because throughout $[0,1)$ its excess over the parked coordinate is less than $a<h$. Once both coordinates are in $J$, any pair of larger rotation counts with both target phases in $J$ is reachable by two successive single-coordinate rotations. Irrational rotation visits each subinterval of $J$ at arbitrarily large counts. Repeating the requests for a countable basis of rectangles in $J^2$ therefore gives visits to every basis rectangle at arbitrarily late times along a single trajectory.

For the upper bound on the loss, follow the same Alice word as the $h=0$ schedule but evaluate its physical payoff at $h=-\varepsilon$. At an ideal move input let $s$ be the smaller coordinate and $M$ the larger. Only one off-diagonal entry changes, namely the candidate from the parked coordinate into the moving column. At $h=0$ its gap above the diagonal candidate is $M-s$. Thus the update at $-\varepsilon$ on the ideal input is componentwise at least the next ideal score vector minus $\ell=\max(0,\varepsilon-M+s)$ in every coordinate. On the return the analogous loss is zero. Monotonicity and constant equivariance give the physical terminal bound $-2/3-\sum\ell$. Replacing $M$ by 1 in $\ell$ changes its mean over moves by $o(1)$, since $M\to1$. For each coordinate considered by itself, its successive move inputs are $\{j\theta\}$ for $j=0,1,\ldots$, irrespective of interleaving. These samples equidistribute by the geometric sum for each nonzero Fourier mode and Weyl's criterion. For $0<\varepsilon\le1$ the two streams together give limiting loss per move

$$
 \int_0^1 \max(0,\varepsilon-1+s)\,ds=\varepsilon^2/2 .
$$

Any bounded stream contributes vanishing weight. A move and return take two edges, which proves $V(-\varepsilon)\ge-\varepsilon^2/4$.

For the lower bound on the loss, fix $0<\varepsilon\le1$ and a legal block with any finite starting scores. Suppose its total physical mean loss at $h=-\varepsilon$ is at most $\varepsilon/12$. The lossy loop cannot occur. At step $t$, write $U_t$ for the physical scores and let $d$ be the current diagonal vector. Put $v_j=U_{t,j}+d_j-F_e(U_t)_j\ge0$. The sum of the three deficits is three times the mean loss on the step. Form virtual scores $Z_t=U_t+S_t$ by accumulating the diagonal increments only, where $S_t$ is the sum of the earlier deficit vectors and the starts agree. Write $a=\varepsilon/4$. For each off-diagonal entry $d_j+c_{ij}$, the physical minimum gives

$$
 Z_{t,j}-Z_{t,i}\le c_{ij}+v_j+(S_t)_j-(S_t)_i\le c_{ij}+a .
$$

The last bound uses the total block budget on column deficits. It applies to tied minima as well.

At every virtual move input, the two differences lie in $[-a,1+a]$, and the coordinate being advanced is smaller than the other by at least $\varepsilon-a$. It moves by $\theta$ or $\theta-1$, and the virtual return acts as the identity. The maximum is nondecreasing between move inputs. When the moving coordinate changes, the one just advanced has become the larger by at least $\varepsilon-a$, so the maximum increases by at least that much. The number $J_0$ of constant-coordinate runs satisfies $J_0\le 1+(1+2a)/(\varepsilon-a)\le 3/\varepsilon$. In run $i$, write $K_i$ for the parked maximum. The moving inputs lie in $[-a,K_i-\varepsilon+a]$ and rotate modulo one. They avoid a complementary open arc of length $g_i=1-K_i+\varepsilon-2a\ge\varepsilon/4$, with $g_i\le1$ for a nonempty run.

The continued fraction of $\theta$ is $[0;2,2,\ldots]$. The first convergent denominator $q>4/g_i$ satisfies $q\le12/g_i$ by the recurrence for denominators. If $p/q$ is that convergent, each of the first $q$ orbit points lies at circular distance less than $1/q$ from its corresponding point on the shifted grid with spacing $1/q$, since $|\theta-p/q|<1/q^2$. These grid points are distinct. The orbit points therefore have covering radius at most $3/(2q)$ and leave no gap as long as $g_i$. The complementary open arc must be hit among those $q$ points from every starting phase, so run $i$ has fewer than $q$ moves.

Counting $k$ runs back from the last, the rise in parked maxima gives $g_i\ge(\varepsilon/4)(1+3k)$. Hence, if there is at least one run, the move count is at most

$$
 \frac{48}{\varepsilon}\sum_{k=0}^{J_0-1}\frac{1}{1+3k}
 \ \le\ \frac{48}{\varepsilon}
          \left(1+\frac{\log(10/\varepsilon)}{3}\right).
$$

There is at most one more return than moves, including a block with no moves. Thus the edge count is at most $(96+32\log(10/\varepsilon))/\varepsilon+1$, strictly less than $N(\varepsilon)$. Every actual length-$N(\varepsilon)$ block therefore loses more than $\varepsilon/12$ in mean. Splitting a word into such blocks from the physical zero start, the terminal minimum is bounded above by the terminal mean, which is at most $-\lfloor |w|/N(\varepsilon)\rfloor\varepsilon/12$. This proves the other side of the bracket. For $\varepsilon>1$ no move is tight, so there is no tight walk of length two. The compact block-loss argument of Theorem 2.2, here with upper bound zero and $H=0$, gives $V(-\varepsilon)<0$ in that case as well. Finally, a uniform cost shift adds $n\tau$ to every length-$n$ payoff. $\square$

## 4. Finite representation obstructions

**Theorem 4.1 (Value and exact tight graph).** The value profile of Definition 3.1 is not finitely piecewise affine on any neighborhood of zero, even restricted to parameters in $K$. In particular, a finite directed graph with finitely piecewise-affine edge weights in $h$, evaluated by its maximum reachable cycle mean, cannot reproduce the family's closed comparisons $V(h)\ge\tau$ for every $\tau\in K$ on such a neighborhood. This also holds for finitely many such graphs selected on finitely many parameter intervals, with fixed topology and start sets on each interval. At $h=1$, the exact reachable tight graph from zero at phase $A$, sampled at $A$ by composing each move with its return and labelled by the moved coordinate, admits no effective finite-track first-order presentation over a word whose monadic second-order theory is decidable.

**Proof.** By Theorem 3.2 the value is strictly negative immediately to the left of zero, while $|V(h)|\le h^2/4$ there. An affine piece on a left neighborhood of zero would have both intercept and slope zero, by taking limits along field inputs. This contradicts strict negativity. On each interval of affine edge weights a finite graph's maximum reachable cycle mean is the maximum over finitely many reachable simple cycles of their affine averages. It is therefore finitely piecewise affine. Density of $K$ implies that matching all closed field-valued comparisons determines the real value at each field parameter. The finite-graph obstruction concerns the whole comparison profile as $\tau$ varies.

At $h=1$, the two coupling inequalities hold throughout $[0,1)^2$. From zero exactly one wrap choice is legal for each moving coordinate at each reachable step, because reaching the wrap cut would require a positive multiple of $\theta$ to be integral. Thus at each visit to $A$ the state has the form $(\{n_x\theta\},\{n_y\theta\})$ for $(n_x,n_y)\in\mathbb N^2$. Irrationality makes the count pair unique, and independently advancing either coordinate reaches every pair. The two labelled successors increase the corresponding count by one. This is the directed quadrant grid.

The monadic second-order theory of this grid is undecidable. A finite Wang tile set is expressed by one monadic predicate per tile, requiring them to partition the grid and to obey the two local colour-matching rules. A plane tiling restricts to a quadrant tiling. Conversely, a quadrant tiling supplies translated patches of every finite size, and compactness assembles a plane tiling. Berger's theorem [3] then gives undecidability. In a finite-track first-order presentation, vertices are represented on finitely many copies of the word positions with first-order domain and successor formulas. Translating a monadic set variable to a tuple of monadic set variables, one per track, translates grid sentences into the word's monadic second-order theory. This contradicts decidability and also applies to a presentation of the full labelled tight graph, in which the $A$-to-$A$ successors are first-order definable by a move and a return. $\square$

**Remark 4.2 (Projective dimension at the boundary).** For $-\theta<h<0$, every legal matrix product of length at least $N(-h)$ has projective image dimension at most one. Here dimension is the largest cell dimension of the piecewise-affine image in the plane of score differences. On an open affine cell of a single step, away from column tie lines, dimension two requires three distinct winning predecessors, hence a permutation. Summing the strict comparisons against the columns changed by any other permutation shows this assignment is uniquely minimizing. For $X_\delta$ the two-cycle sums of the off-diagonal residuals are $b_\delta-a_\delta,1,1+h$ and the three-cycle sums are $b_\delta+1,1+h-a_\delta$. All are positive for $h>-\theta$, using $a_\delta\le1-\theta$. The index exchange preserves these sums, and the return also has positive nontrivial cycle sums. Thus the moves and return have unique diagonal assignments. A loop already has point image. If a product had dimension two, some full-dimensional affine cell of a common refinement would have rank two at the end. Each prefix would then have rank two on that cell, so intermediate tie lines pull back to sets of empty interior. At a generic point in the cell every step would use its unique diagonal assignment, giving a tight walk. The length bound from Theorem 3.2 rules this out. This chamber argument is the local form of the tropical rank criterion in [2].

At $h=0$, take virtual initial differences $x=1/10$ and $y=1/5$. Each of $x,y,x-y$ remains outside $\mathbb Z+\sqrt2\,\mathbb Z$ along the smaller-coordinate rotation schedule. Thus the boxed inputs and outputs avoid endpoints and wrap cuts, and the moving coordinate is strictly smaller. All chosen diagonal minima, including on returns, are strict. The corresponding products have a rank-two affine cell at every finite length, and each finite prefix retains strict inequalities for $h$ sufficiently close to zero on the left. The length bound for image dimension drop therefore cannot be uniform up to $h=0$.

## 5. References and proof status

[1] Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1 (2026). Section 2.2 supplies the graph conventions, §4 supplies the offline maximin and equation (6), and §6 poses the quadratic-field questions. https://arxiv.org/html/2603.21449v1

[2] Mike Develin, Francisco Santos and Bernd Sturmfels, *On the rank of a tropical matrix*, in *Combinatorial and Computational Geometry*, MSRI Publications 52 (2005), 213–242. Theorem 4.2 identifies tropical rank with one more than the dimension of the tropical convex hull. https://arxiv.org/abs/math/0312114

[3] Robert Berger, *The undecidability of the domino problem*, Memoirs of the American Mathematical Society 66 (1966). The undecidability input to Theorem 4.1 is the plane domino problem. https://doi.org/10.1090/memo/0066

**Proof status and provenance.** This is an unpublished paper draft. The original claims are the three numbered theorems, proved here in ordinary mathematical prose. Their Lean kernel verification remains outstanding. The source proof is q61-three-state-assignment-threshold.txt. Two separate Codex sessions using the same model as the source proof session reviewed the mathematics through sshx. The first (6b0ab50ce2ad85d8005ef779) checked the reduction, dynamics, dimension and obstructions and returned a comment identifying the need to align the reverse construction with its computed bound. The revised proof incorporates the isolated dummy loop. The second (6b0aba05440b8fd14d51e8b6) approved that correction and the quantitative block-loss argument. The review records include exact finite checks of representative words and products. The unbounded-length and asymptotic claims follow from the proofs above.

## 追加锚（本行以下为增补区）

## 6. 增补一·Decidability under a coefficient-line certificate

**本批导航。** This first append extends Theorem 2.2 of the 28 November 2026 draft with a decision procedure under a supplied invariant certificate. Section 6 includes a complete three-state example and a counterexample to wordwise transfer from the full projective domain. Section 7 records the open problem and the independent review.

**Theorem 6.1 (Three-state games with coefficient-line certificates).** Let Alice and Bob use finite primitive directed multigraphs, let Bob have three vertices, and take payoffs in $K=\mathbb Q(\sqrt 2)$. Use the free-endpoint payoff and the zero starting scores of Definition 2.1, allowing $M_e(i,j)=+\infty$ for missing Bob transitions. Put $\alpha=\sqrt 2$ and $\Lambda=\mathbb Z+\alpha\mathbb Z$. Work in units given by a common positive integer scale that puts the finite matrix entries in $\Lambda$. A supplied certificate consists, at each Alice vertex $u$, of a bounded closed polytope $D_u$ with integer linear forms and right sides in $\Lambda$, and a finite list of affine coefficient lines $a+\mathbb Z v$ with $a\in\mathbb Z^2$ and $v\in\mathbb Z^2$ nonzero and primitive. The polytope convention allows rational normals and $K$-valued right sides after clearing denominators. Line offsets are specified in the lattice of the scaled coordinates. The certified fibre is

$$
 S_u=\{z\in D_u:z=p+\alpha q,\ p,q\in\mathbb Z^2,\
                     q\in a+\mathbb Z v\ \text{for some listed }(a,v)\}.
$$

The certificate is valid if $0\in S_u$ for every $u$ and $f_e(S_u)\subseteq S_w$ for every edge $e:u\to w$, where $f_e$ is the actual update of the two score differences. Validity is decidable.

For a valid certificate, finiteness of the phase-labelled projective graph reachable from the physical zero starts is decidable. So is exact reachability from those starts of a specified point of $K^2$ at a specified phase or at any phase. If the reachable graph is finite, one can compute the exact value $V\in K$ and construct an eventually periodic optimal Alice walk.

If Bob is complete, equality $V=\lambda$ to the maximum Alice cycle mean of the minimum assignment means $g(e)$ in Theorem 2.2 is decidable, including for an infinite reachable graph. This is equivalent to the existence of arbitrarily long zero-loss walks with arbitrary real initial inputs in the full projective domain $`D_*`$ of Theorem 2.2, denoted $D$ there. A negative answer computes a strict upper bound on $V$ in $K$, below $\lambda$.

**Proof.** The recurrence of Definition 2.1 still applies because every Bob column has a finite candidate. For primitive Alice, repeating an optimal length-$n$ block with connectors of a fixed length gives the same existence proof for $V$. Splitting any legal Bob response along the blocks gives a lower bound by the sum of the free-endpoint block minima, with the connectors and final padding bounded below by their lengths times the least finite cost.

Writing $z_0=0$, each finite predecessor list $(i_0,i_1,i_2)$ determines a closed chamber by requiring its candidate to be minimal in each column. On it,

$$
 f_e(z)=Tz+d,\qquad
 (Tz)_j=z_{i_j}-z_{i_0},\qquad
 d_j=M_e(i_j,j)-M_e(i_0,0)\quad(j=1,2).
$$

All applicable chambers agree on ties. The chamber inequalities use coordinate differences and constants in $\Lambda$. The possible linear parts form a finite semigroup, including the identity, because the predecessor maps of $\{0,1,2\}$ compose and the common subtracted coordinate cancels.

**Certificate validation.** On coefficient line $q=a+nv$, set $k=p+\lfloor n\alpha\rfloor v$. With $\{r\}=r-\lfloor r\rfloor$, the score is

$$
 z=\alpha a+k+v\{n\alpha\}.
$$

Boundedness of $D_u$ gives a computable finite integer range for each component of $k$. For instance, coordinate bounds on $D_u-\alpha a$ can be enlarged by $|v_j|$ in coordinate $j$. Call the corresponding finitely many choices $(u,a,v,k)$ charts. Replacing $\{n\alpha\}$ by $0\le t\le 1$ gives a compact segment in each chart. The closure of $S_u$ is contained in their union intersected with $D_u$, including limits with $t=1$. Let $\mathcal H_u$ be the finite collection of their full affine lines, with the chart data retained. In particular the physical reachable closure has empty interior in the projective plane.

For fixed source chart and chamber, write $d=d^{(0)}+\alpha b$ with $d^{(0)},b\in\mathbb Z^2$. The output irrational coefficient is $Ta+b+nTv$. If $Tv=0$, membership of this fixed vector in the target coefficient lines is an integer linear test. Otherwise a coincident target coefficient line contains every output coefficient, because its direction is primitive. A parallel distinct line contributes nothing, and a transverse line contributes at most one integer $n$, obtained by solving the intersection equations. The source polytope, the chamber and the target polytope tests are comparisons of $\{n\alpha\}$ with cuts in $K$ after constant inequalities have been evaluated. Failure of inclusion is thus a Boolean combination of these comparisons and a finite list of exact integer tests. Check all exceptional indices directly. For the remaining indices, split $[0,1)$ at the cuts. Every nonempty open cell occurs along each integer tail by irrational rotation, and each singleton $\beta\in[0,1)$ is hit precisely if $\beta=r+\alpha s$ has $s=n\in\mathbb Z$ and $r\in\mathbb Z$, with $n$ among the remaining indices. This also handles isolated failures and endpoints. Checking every chamber and chart, together with the direct zero tests, proves decidability of validity.

**Interpretation over one rotation word.** The construction also works on fibres without an invariance hypothesis and can impose extra closed affine guards over $K$. Represent a score by every chart to which it belongs. Retain a labelled edge between two representations only when both endpoints lie in the specified fibres, the chamber and guard hold, and the output equals the actual score represented at the target.

For aligned coefficient lines with $Tv\ne0$, the target index satisfies

$$
 Ta+b=a'+cv',\qquad Tv=hv',\qquad n'=hn+c,
 \qquad c,h\in\mathbb Z,\quad h\ne0 .
$$

Primes refer to the target chart and integrality follows from primitivity of $v'$. The output equality is affine in $t=\{n\alpha\}$ on the finitely many pieces defined by $\lfloor ht+c\alpha\rfloor$, since $\{n'\alpha\}=\{ht+c\alpha\}$. These tests retain the chart offset $k'$ through the actual score equality. If $Tv=0$, the affine image of a fixed source chart is one score, so the target chart index is fixed, with the source still subject to the tests. In a transverse coefficient intersection both indices are fixed. Parallel distinct lines give no edges. Call the fixed-target cases exceptional edges.

Define the width of $v$ to be $\max(0,v_1,v_2)-\min(0,v_1,v_2)$. Three distinct predecessors give an integral projective permutation with integral inverse. It preserves width and primitivity, so the aligned multiplier is $h=\pm1$. A repeated predecessor gives at most two levels among the components of the normalized output triple. If $Tv\ne0$, the primitive output direction has width one and $1\le |h|\le\operatorname{width}(v)$. Thus a rank-one branch can carry the index and can multiply it when the source width exceeds one.

For a width-one chart use index $m=n$. For a chart of width $W>1$ make $W$ copies indexed by $\ell=1,\ldots,W$, with $m=\ell n$. Keep permutations within the same copy number. For an aligned drop from width $W>1$ to one, use the source copy $\ell=|h|$. Every aligned transition now has the form $m'=\pm m+c_0$ with a fixed integer $c_0$. Let exceptional edges connect all compatible copies. Every represented edge is exact. Conversely, choose charts and branches along an arbitrary finite physical path. Between successive exceptional edges, the width can drop from greater than one to one at most once. On the wider prefix use the copy number given by that drop, or any common copy number if there is no drop. This yields a lift with all Alice labels and the full length, including on the initial and final portions. A start or query uses all its representations. Each physical vertex has uniformly finitely many representations, so finiteness of the lifted reachable set is equivalent to physical finiteness.

Fold $m$ to the nonnegative position $M=|m|$ with the sign in finite control and one sign convention at zero. Take $P$ divisible by all copy numbers. Label position $M$ by its residue modulo $P$ and by comparisons of $\{M\alpha/P\}$ with finitely many cuts in $K$, including $0$ to account for the wrap of the fractional part. The residue tests $\ell\mid m$, and on a valid copy

$$
 \{n\alpha\}=\bigl\{ (P/\ell)\operatorname{sgn}(m)\{M\alpha/P\}\bigr\}.
$$

The floor changes, affine guards and endpoint tests produce only finitely many cuts. On each sign track the relation $m'=\pm m+c_0$ gives a fixed displacement and target sign for $M>|c_0|$. The remaining positions form a finite table. Fixed displacements use finitely many successor steps. Exact index tests, including the fixed endpoints of exceptional edges, are first-order definable in the linear order. This gives a finite-track first-order interpretation of the graph in the labelled one-sided word.

The word is computable and has an effective generalized almost-periodicity regulator. Each cut is hit at a computable position or never, by comparing the two field coefficients in $M\alpha/P-\beta\in\mathbb Z$. Beyond a computable prefix there are no cut hits or additional fixed-position marks. For factors of length $r$, fix the starting residue modulo $P$ and pull the cuts back by the first $r$ rotation shifts. Their open cells determine all factors on the tail. Along the chosen residue the step is rotation by $\alpha$. For each nonempty open cell, search for a finite collection of its backward translates by consecutive steps whose union covers the circle. Exact interval comparison decides each cover test, and minimality and compactness ensure termination. This gives computable gap bounds in ordinary word positions for all factors occurring on the tail. Every other factor can start only in the finite prefix. The effective generalized almost-periodicity criterion of Muchnik, Pritykin and Semenov gives a decision procedure for the monadic second-order theory of the word [4].

Use a monadic set per track to express reachability. A vertex is reachable if it lies in every tuple of sets containing the starts and closed under edges. The finite-path reachable set itself is one such closed tuple. Finiteness says that some word position bounds all reachable representatives. A query in $K^2$ first tests membership in the scaled lattice, then computes its chart indices and tests reachability of any of its representations at the requested phases. These sentences give the physical decisions by path lifting.

If the physical graph is finite, enumerate it from the zero starts using exact arithmetic in $K$, with weight $m(F_e(z))-m(z)$ on each edge, where $m(A)=\min_j A_j$. These weights telescope to $W(w)$. The maximum reachable cycle mean bounds every long path from above up to an additive constant, by deleting cycles and bounding the remaining simple path. A path to a maximizing cycle followed by repetitions achieves that mean in the limit. Finite cycle computation and division by the common scale give $V$ in the original units.

**The assignment bound and the actual closure.** Assume Bob is complete. Write $b(A)$ for the mean score. Fix a minimizing permutation $\sigma_e$ on each edge and let $H(u)$ be the maximum weight of a walk from $u$ in the weights $g-\lambda$, allowing the empty walk. Removing nonpositive cycles reduces the computation to finitely many simple paths. Prepending an edge gives $g(e)\le\lambda+H(u)-H(w)$. The nonnegative loss on $e:u\to w$ is

$$
 L_e(z)=\lambda+H(u)-H(w)-[b(F_e(z))-b(z)].
$$

It vanishes exactly when the potential inequality for $e$ is an equality and each designated candidate in $\sigma_e$ achieves its column minimum. Indeed, the loss is the potential slack plus one third of the sum of the three nonnegative candidate deficits. Thus the zero-loss guard uses only closed difference inequalities with matrix differences in $\Lambda$, even if the potential and mean weights have denominators. On the guard the update is the designated affine projective permutation, with ties permitted.

Let $R=\max_{e,i,j,k}|M_e(i,j)-M_e(i,k)|$ and let $`D_*`$ consist of normalized triples of spread at most $R$. Comparing two column minima via a row minimizing one of them shows that every update lands in $`D_*`$. If a length-$N$ word is tight from some $z$ in $`D_*`$, its virtual terminal mean equals $b(z)+N\lambda+H(u)-H(w)$, and its virtual terminal minimum differs from that mean by at most $R$. Monotonicity and common-shift equivariance bound the change in its terminal minimum when starting from physical zero by $\|z\|_\infty\le R$. Therefore $W(w)\ge N\lambda-3R-\operatorname{osc}H$. Together with telescoping nonnegative losses, this proves that unbounded virtual tight lengths give $V=\lambda$.

Let $C$ be the phase-labelled family whose fibre $C_u$ is the closure of the actual normalized scores reachable at $u$ from physical zero. These fibres are compact, forward invariant by continuity, and contained in $`D_*`$ and in $D_u\cap\bigcup_{L\in\mathcal H_u}L$. If no length-$N$ word is tight from $C$, the total loss has a positive minimum over the finitely many legal length-$N$ words and their respective compact starting fibres. Every physical word splits into such $N$-blocks and a remainder with nonnegative loss, giving $V<\lambda$. Consequently equality yields a tight witness in $C$ for each length. The argument needs only existence of these closure witnesses.

**Finite boundary witnesses.** Use all linear forms of all $D_u$ and all coordinate differences $z_i-z_j$ as a finite list of forms $\ell_0$. Choose a positive integer $B$ divisible by all nonzero integers $|\ell_0(Tv)|$ obtained using the listed directions and the finite semigroup of predecessor linear parts, including the identity. Use $B=1$ when the list of nonzero integers is empty. Form an auxiliary tight graph with coordinates multiplied by $B$, polytopes $BD_u$, and coefficient lines $Ba+\mathbb Z v$. In original units its scores belong to $B^{-1}\Lambda^2$. It keeps precisely the designated tight updates whose endpoints lie in these fibres. Invariance of the auxiliary fibres is unnecessary.

Define a finite set $J$ of phase-labelled scores in original units. Keep only points belonging to the auxiliary fibres.

- For each line in $\mathcal H_u$, include its transverse intersections with the hyperplanes of the domain inequalities, outgoing physical chamber inequalities and outgoing tight guards at $u$. Constant inequalities contribute no hyperplanes.
- For each physical affine branch of $e:u\to w$ and each source chart line, include its image point at $w$ if the line collapses. If the image is a line, include its transverse intersections with the chart lines in $\mathcal H_w$, at phase $w$.

Every point on the list is computable by linear algebra over $K$. Every finite word tight from $C$ has a witness in the auxiliary graph with the same labels and length and visiting $J$. To see this, approximate its initial score by actual reachable scores and run the fixed word from each. Pass to a subsequence fixing the chart at each time and a closed physical chamber at each step. Continuity and closedness place the limit on those chart lines and chambers, including at ties or when an original rotation fraction tends to $1$.

Start from the **full** initial chart line $z(t)=\alpha a_0+k_0+v_0t$ and compose the recorded affine branches. Pull back the domains at every time, the chosen physical chamber inequalities and the tight guards. These impose a nonempty closed bounded interval $I$ of $t$ containing the limit parameter. Boundedness follows from the starting domain. The interval can be a singleton. Each inequality has constant in $\Lambda$ and integer slope from the list used for $B$. Every endpoint has an active inequality with nonzero slope and belongs to $B^{-1}\Lambda$. Using the full chart line ensures that the endpoints come from these constraints.

Before any line collapse or transverse image, the image of each chart line coincides with the next chart line because the parallel lines meet at an approximant's score. The image coefficient line also coincides with the next coefficient line over $\mathbb R$, using the irrational coefficient of an approximant in the affine formula $q'=Tq+b$. If $t=(p+\alpha n)/B$, the irrational coefficient of $Bz(t)$ starts at $Ba_0+nv_0$ and then propagates by $q'=Tq+Bb$. Parallel alignment and primitivity ensure membership in $Ba_j+\mathbb Z v_j$ at each of these times. Real membership follows from the domain inequalities in $I$. Auxiliary chart indices may differ from the recorded indices.

If the first exceptional line image is transverse, all approximants have the same target intersection point. The preceding noncollapsed line maps and the transverse step are injective along the relevant lines, so the original input is fixed along the subsequence. The limit itself is an original lattice trajectory and visits the intersection in $J$. If the first exception is a collapse, its target point and the subsequent recorded affine iterates are constant in $t$. The approximants attain them, so they are original lattice scores in their recorded fibres. Either endpoint of $I$ supplies auxiliary lattice membership up to the collapse and the fixed scores supply it from there on. The collapse target lies in $J$. If every step aligns, take an endpoint of $I$. An active inequality of nonzero slope cuts the chart line at its corresponding phase transversely, so the trajectory again visits $J$. In all cases the inequalities of $I$ ensure that the recorded maps give the actual minima and zero loss.

The auxiliary tight graph is covered by the rotation-word interpretation. Its aligned updates have multiplier $\pm1$ because they are permutations, and its transverse transitions have fixed indices. Each edge label is injective on its tight domain, so the graph has finite degree in both orientations, including chart multiplicities. Arbitrarily long walks visiting $J$ exist exactly when, in at least one orientation, the graph reachable from $J$ is infinite or contains a positive-length closed walk. An infinite reachable set in a graph of finite out-degree gives unbounded path lengths. A positive-length closed walk can be repeated. Conversely split a walk at a visit to $J$. If both reachable sets are finite and acyclic, both halves have bounded length. Test the two reachable-set bounds and, in each orientation, test for a reachable edge $x\to y$ with a return path from $y$ to $x$, allowing a length-zero return. Use all representations of $J$. These are monadic second-order sentences over the rotation word.

At equality the witnesses in $C$ give arbitrarily long auxiliary walks visiting $J$. Conversely such walks are real tight walks. The first step of any positive-length auxiliary walk enters $`D_*`$, so deleting it yields unbounded lengths from the full domain. This proves the decision with its arbitrary-real input quantifier. If the decision is negative, enumerate lengths until some $N$ has no tight word from $`D_*`$. At a prescribed length this is exact feasibility of finitely many closed affine systems over $K$. The equivalence just proved ensures termination. Minimize the total loss over all length-$N$ words and their inputs in $`D_*`$ by exact linear optimization on their finite closed chamber decompositions. The resulting $\Delta\in K$ is positive by compactness, and the block argument gives $V\le\lambda-\Delta/N$ in scaled units. Dividing the bound by the initial scale gives the bound in the original units. $\square$

**Proposition 6.2 (A complete primitive example with three arms).** There is a valid certificate with an infinite physical reachable graph, strict rank-two, rank-one and constant branches at reachable scores, and a phase whose reachable closure consists of three segments meeting at a point with full affine span in the projective plane. Actual continuation payoffs determine both coordinates there, and the closure admits no continuous injective coordinate in $\mathbb R$. The value is the assignment bound $0$ and is attained by a rotation word. Every eventually periodic Alice word has strictly smaller rate.

**Proof.** Bob has one edge for every ordered vertex pair. Alice has phases $A,B$, two loops at $A$, three edges $A\to B$, and two edges $B\to A$. The adjacency square is positive. Let $\theta=\sqrt 2-1$. For $\delta\in\{\theta,\theta-1\}$ use the loop matrix

$$
 M_\delta=
 \begin{pmatrix}0&1&4\\ \delta&\delta&\delta\\4&4&0\end{pmatrix}
 -\frac{\delta}{3}\mathbf 1_{3\times3},
$$

where $\mathbf 1_{3\times3}$ is the all-ones matrix. For the three outbound edges use predecessor lists $(0,1,2)$, $(0,2,1)$, $(0,1,1)$. In each column put zero in the designated row and $4$ in the other two rows. Subtract $4/3$ from every entry of the third matrix. Use constant rows on the two returns, with row values $(0,-4,0)$ and $(0,0,-4)$, respectively.

In the unscaled coordinates $x=z_1,y=z_2$, at $A$ use $0\le x\le1$ and $|y|\le(3-2\sqrt 2)/3$. At $B$ use $[0,1]^2$. With common scale $3$, use the coefficient line through zero in direction $(1,0)$ at $A$ and the three lines through zero in directions $(1,0),(0,1),(1,1)$ at $B$. The $A$ line makes $3y$ an integer, and the bound forces $y=0$. On an $A$ loop put $s=x+\delta$. Before subtracting the common cost shift, the column minima are $(\min(0,s),\min(1,s),\min(0,s))$. The projective output is $(\max(0,\min(1,s)),0)$. The strict predecessor lists are $(0,1,2)$ for $0<s<1$, $(1,1,1)$ for $s<0$, and $(0,0,2)$ for $s>1$. These give ambient ranks two, zero and one. The outbound predecessors are strict on the whole $A$ fibre and give $(x,0),(0,x),(x,x)$. In particular the last edge carries the irrational index along a rank-one branch. Each return resets to zero. Since the minimum input score on the $B$ fibre is zero, the return payoff increments are $x-4$ and $y-4$. These formulas verify invariance, including at the clipping endpoints.

Starting from zero at $A$, choose the loop with $x+\delta\in[0,1)$, giving $x_n=\{n\theta\}$. Every physical score at $B$ is a zero start or one of the three outbound images of an $A$ score on $0\le x\le1$, $y=0$. The rotation orbit is distinct and dense in $[0,1]$, so the closure at $B$ is exactly the union of the three resulting segments. The two axis segments give full affine span, and the return increments recover $x$ and $y$. A continuous injection into $\mathbb R$ would send each arm to a nondegenerate interval with the common endpoint at the image of zero. Two intervals would overlap on the same side of that point, violating injectivity. The positive loop at zero uses $0<s<1$, the negative loop at zero uses $s<0$, and the positive loop at the reachable $x=2\theta$ uses $s=3\theta>1$.

The first five assignment means are zero. On each loop the designated diagonal sum is zero, and an input with $0<s<1$ makes this assignment attain all column minima. The first two outbound matrices have an all-zero assignment. In the third, the least unshifted assignment sum is $4$ because two columns share a designated row and an assignment with exactly one off-designated entry exists. Both returns have assignment mean $-4/3$. Thus $\lambda=0$. The rotation loops keep mean zero and the terminal minimum is $-x_n/3$, giving $V=0$. The starting point at $A$ belongs to $J$ via the transverse boundary $x=0$, so this rotation also witnesses the positive graph test. A repeated Alice period visiting $B$ includes a return and has strictly negative assignment mean. An $A$-only period of length $r$ has total increment $D=r\theta-k\ne0$ for an integer $k$. The constant Bob paths in rows 0 and 1 bound its rate by $\min(-D/3,2D/3)/r<0$. A fixed Alice prefix changes the starting score of the tail by a bounded amount, so the same rate bounds hold for eventually periodic words. $\square$

**Translated example.** Enlarge the $A$ interval for $x$ to $[0,2]$ and the $B$ box to $[0,2]^2$. The same fibre computations apply, since the off-designated cost is $4$. Take $\phi=(0,-2,0)$ and replace each entry by $M_e(i,j)+\phi_j-\phi_i$. The equality $F'_e(Z+\phi)=F_e(Z)+\phi$ translates both projective domains by $(-2,0)$ and preserves the coefficient lines and assignment means. The new physical zero corresponds to the old $(2,0)$ at either phase, so this is a valid certificate. The translated virtual rotation starts at $(-2,0)$ in $`D_*`$ because the translated return rows have spread $2$. It is tight and gives $V=\lambda=0$. At the new physical zero at $A$, both loops have old $s=2+\delta>1$ and lose strictly. An outbound edge must be followed by a return, which always has positive loss by its negative assignment mean. A word starting at $B$ begins with a return. Thus no length-two tight word starts at physical zero.

**Proposition 6.3 (Failure of wordwise transfer from the full domain).** With complete three-state Bob and a valid coefficient-line certificate, a word tight from $`D_*`$ may have no witness with the same labels in the auxiliary graph. This can happen at every length even at equality. When $V<\lambda$, existence of an auxiliary witness of a fixed length can fail even if labels are disregarded.

**Proof.** Alice has one vertex and two loops $e,h$. Let $M_e$ have constant rows with values $0,\alpha,\alpha$. Let $M_h$ have diagonal entries $c$ and all other entries $c+\alpha$. Use $`D_*`$ itself as the certificate domain, with the single coefficient line through zero in direction $(1,0)$ in the scaled lattice. Here $`D_*`$ consists of triples $(0,x,y)$ of spread at most $\alpha$. On it $e$ resets to zero and $h$ acts as the identity projectively, because the diagonal candidates minimize all columns. The certificate is valid and the actual closure is $\{0\}$.

The assignment means are $g(e)=2\alpha/3$ and $g(h)=c$. When $g(e)=\lambda$, its guard is tight precisely if the three row candidates $0,x+\alpha,y+\alpha$ are all equal. This forces $`(x,y)=(-\alpha,-\alpha)\in D_*`$. Its $y$ component has nonzero irrational coefficient in every positive integer scaling and is excluded from the auxiliary fibre. For $c=0$, $\lambda=2\alpha/3$, and $e$ is a one-step tight word in $`D_*`$ while the auxiliary graph has no tight edge. In this case every physical state is zero and $V=0<\lambda$. For $c=2\alpha/3$, repetition of $h$ from zero gives $V=\lambda$. The words $eh^{N-1}$ are tight from $(-\alpha,-\alpha)$ for every $N\ge1$, and none has an auxiliary witness of the same labels. Repeating $h$ from zero provides the unbounded tight lengths used by the decision procedure. $\square$

## 7. 本批的来源、边界与核验

**文献表态。** Tom Meyerovitch and Aidan Young's *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, supplies the primitive graph conventions and the offline maximin in equation (6). Alice chooses the whole legal walk before Bob minimizes over responses with both endpoints free. Question 6.1 asks whether an algorithm outputs the exact $V(G,H,P)$ in finite time for arbitrary primitive inputs with $P$ in $\mathbb Q(\sqrt 2)$, and whether this value always belongs to that field. The arbitrary-real starting domain in §6 arises from the assignment comparison in Theorem 2.2. The coefficient-line decision and its examples are additions proved in this volume. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

[4] An. A. Muchnik, Yu. L. Pritykin and A. L. Semenov, *Sequences close to periodic*, arXiv:0903.5316v1, Theorem 3.1.6. The cited external result is the monadic decision criterion for a computable generalized almost-periodic word with a computable regulator. [Theorem 3.1.6](https://arxiv.org/html/0903.5316v1#S3.SS1.Thmtheorem6)

**产地与核验。** The research source is `q61-three-state-single-drift.txt`. It extends the two-state rotation-word argument in `q61-two-state-quadratic-score-finiteness-mso.txt` and uses the assignment comparison in `q61-three-state-assignment-threshold.txt`, developed in §2 of this volume. A separate Codex session reviewed the candidate through sshx on 28 November 2026. Its result approved the theorem, checked the primary source and the monadic criterion, and verified that label-preserving transfer holds for closure witnesses while the full-domain equivalence concerns unbounded lengths. The review also replayed the seven assignment means, 2,001 rotation states, the rank and tie cases, the translated example and both counterexample settings using exact arithmetic in $K$. The proofs above establish the unbounded and asymptotic conclusions. The research workspace preserves the review record at `consensus-rnd/sshx/q61-three-state-single-drift-review-01a1da1d-20261128/attempt-1/result.json`.

**结果范围。** The finite-graph case gives exact value recovery and field membership. In the complete-Bob infinite-graph case the test decides the single closed comparison $V\ge\lambda$, equivalently $V=\lambda$. At equality the exact value is the computed $\lambda$. When $V<\lambda$ the test returns a field-valued upper bound. Exact recovery and field membership remain open for general inputs in Question 6.1, including the general certified infinite-graph case with $V<\lambda$. The proofs and independent arithmetic review are in ordinary mathematics. Lean formalization is outstanding.

## 追加锚（本行以下为增补区）

## 8. 增补二·Undecidable exact attainment at value zero

**本批导航。** Section 8 extends the original game of §2 to a family with two independently varying score coordinates, beyond the coefficient-line hypothesis of §6. Section 9 records the sources and proof status.

**Theorem 8.1 (Exact attainment with two score coordinates).** There is an effective family of finite primitive Alice games with complete three-state primitive Bob and all payoffs in one fixed finite alphabet in $K=\mathbb Q(\sqrt2)$. In every game the value $V$ and the minimum-assignment cycle bound $\lambda$ are both zero. At a phase inside the simulated computation, physical tight prefixes that can complete their current transfer have a score closure containing a square and irrational coefficient pairs contained in no finite union of affine lines. Each of the following predicates is $\Sigma^0_1$-complete under computable many-one reductions on the family.

1. The maximum offline payoff at some positive horizon is exactly zero.
2. From physical zero there is a tight walk traversing a specified edge with a singleton tight guard.
3. There is a positive-length tight closed walk from some real virtual score, with both phase and projective score returning.
4. Some eventually periodic legal Alice word has asymptotic payoff rate $V$ from physical zero.

In a yes-instance the least horizon in (1) equals the least eventual period length in (4). Neither length has a computable upper bound in terms of the game description length.

**Proof.** Alice chooses an entire legal word before Bob minimizes over walks with both endpoints free. Write $A=(A_0,A_1,A_2)$ for the endpoint scores, initialized at $(0,0,0)$, and put $b(A)=\sum_j A_j/3$ and $z=(A_1-A_0,A_2-A_0)$. Each Alice edge has an actual payoff matrix $M_e$, one entry per Bob edge. Splitting off the last Bob edge gives $F_e(A)_j=\min_i(A_i+M_e(i,j))$. For a word $w$, $W(w)=\min_j F_w(0)_j$ and $V=\lim_{n\to\infty}\max_{|w|=n}W(w)/n$, with free Alice starts in the maximum. Monotonicity and equivariance under a common score shift bound the difference between terminal minima from any two finite starts by their initial sup-norm distance, uniformly in the word length.

*Closed lifts and literal payoffs.* Put $\theta=\sqrt2-1$. The phase $P$ uses the closed square $[0,1]^2$ for $z$, and all other phases use $[2,3]^2$. Write $c_v=0$ at $P$ and $c_v=2$ elsewhere, and $t=z-(c_v,c_v)$ for the lift. An operation adds $\theta d$ on the two circles for some $d\in\mathbb Z^2$, with optional tests that specified source circles equal zero. For each tested coordinate allow both $t_i=0$ and $t_i=1$. For each integer wrap $|k_i|\le |d_i|+1$ impose $t'_i=t_i+\theta d_i-k_i$ in the target interval, using $[0,1]$ or a specified literal singleton. Retain every nonempty closed rectangle in the source, including points and segments. The wrap bound follows from $|t_i-t'_i|\le1$ and $0<\theta<1$. This enumerates every permitted transition from every lift, including both representatives at a cut when the target permits them. In projective coordinates each branch is a translation by $\eta_i=c_{v'}-c_v+\theta d_i-k_i$.

For a retained guard $[l_1,u_1]\times[l_2,u_2]$, make a distinct Alice edge with $\eta_0=0$ and matrix

$$
 M_e(i,j)=\eta_j-\frac{\eta_1+\eta_2}{3}+C_{ij},\qquad
 C=\begin{pmatrix}0&u_1&u_2\\ -l_1&0&1\\ -l_2&1&0\end{pmatrix}.
$$

The diagonal candidates sum to the input sum, so $b(F_e(A))\le b(A)$. Equality requires every diagonal candidate to attain its column minimum. Their comparisons give the four guard inequalities and $|z_1-z_2|\le1$, already implied by the source square. Equality therefore holds exactly on the closed guard, ties included, and the actual update there is $z\mapsto z+\eta$. At any guard point, summing the comparisons against any permutation cancels the input scores and proves that the minimum assignment sum is zero. Add an edge of constant matrix $-1$ for every ordered pair of Alice phases. It outputs the input minimum minus one in every column, so the mean falls by at least one. Both adjacency matrices are positive. The assignment weights, given by the minimum assignment sums divided by three, are zero on the guarded branches and $-1$ on the connectors. Their maximum Alice cycle mean $\lambda$ is zero, by the $P$ loops below. Throughout this construction tight means zero loss of mean.

*Transfer with real inputs.* Write $[x]$ for reduction modulo one. The encoding $n\mapsto[\theta n]$ is injective on $\mathbb Z$. With $a,b,r,s$ positive integers and $r\le b$, a transfer has fresh phases $L,R$ and the operations

$$
\begin{aligned}
q\to L &\quad \text{test circle 2, add }(-r,0),\\
L\to L &\quad \text{add }(-b,a),\\
L\to R &\quad \text{test circle 1, add }(s,0),\\
R\to R &\quad \text{add }(1,-1),\\
R\to q'&\quad \text{test circle 2, add }(0,0).
\end{aligned}
$$

Here and below, adding an integer pair means adding its $\theta$ multiple on the circles, and a test requires circle zero. If there are $k$ loops at $L$, its exit pins the original first circle to $[\theta(bk+r)]$, even for arbitrary real input. The second circle at $R$ is then $[\theta ak]$, so the final test requires exactly $ak$ loops at $R$. Thus the completed passages are precisely $(bk+r,0)\to(ak+s,0)$ in integer register notation, $k\ge0$. Each such passage exists by the closed-lift construction. A wrong residue or an overrun can extend a prefix but cannot complete the passage.

*Machine and entry.* Use deterministic CM2 halting as in [5]. The universality construction and the mechanized many-one reductions in [6] give hardness, and step-by-step simulation gives recursive enumerability. A CM2 increment advances to the next index. Its decrement instruction falls through to the next index on zero and otherwise decrements and jumps to its specified index. Map every out-of-range index to a terminal phase $H$, for the initial pointer as well as for all jump and fall-through targets. Prefix counter-initializing increments from two zeros, transferring control to the mapped initial pointer of the given instance. An empty initializer enters that pointer directly. If the resulting entry is $H$, insert an increment of the first counter followed by a test that decrements it and jumps to $H$ on the positive branch. The zero branch can also jump to $H$. The decrement succeeds and restores the counter. Name the resulting nonterminal entry $q_0$. This effective normalization preserves halting, including immediate termination.

At instruction boundaries after $t$ machine steps the registers are $(u2^i3^j5^t,0)$, where $i,j$ are the counters and the seed $u$ is positive and coprime to $6$. For the counter with prime $p\in\{2,3\}$, use the following transfer parameters in the order $(b,a,r,s)$, with separate phases for each allowed row and residue.

$$
\begin{aligned}
(1,5p,1,5p)&\quad \text{increment, }n\mapsto 5pn,\\
(p,5,p,5)&\quad \text{positive decrement, }n\mapsto 5n/p,\\
(p,5p,r,5r)&\quad \text{zero branch for }r=1,\ldots,p-1,\quad n\mapsto 5n.
\end{aligned}
$$

For a test, precisely the positive row completes when $p\mid n$, and otherwise precisely the row for the nonzero residue completes. Hence the machine control and the counter tests agree on the encoding. Every completed passage strictly increases the decoded positive integer even outside the prime encoding, since $5>p$.

At $P$ the two preparation loops add $(1,0)$ and $(0,1)$. A zero-displacement move leads to $X$, whose loop adds $(-1,0)$ and whose exit to $Y$ tests circle 1 and adds zero. At $Y$ the loop adds $(0,-1)$, and its exit to $S$ tests both circles and adds $(1,0)$. At $S$ the loop adds $(6,0)$ and the exit to $q_0$ adds zero, both testing circle 2. This starts the machine at $(1+6h,0)$ for $h\ge0$. Every physical preparation can be cleared by this prelude. From $H$, a circle-2 test and zero displacement lead to $C$. At $C$ the loop tests circle 2 and adds $(-1,0)$. The return $C\to P$ tests both circles, adds zero and requires literal output $z=0$. Its four branches have singleton inputs with $t\in\{0,1\}^2$. Designate the one with $t=(0,0)$. Half-open representatives in $[0,1)^2$ are available at every step of a halting simulation and its cleanup, and they reach this designated branch.

The operation templates are finite across all machines. In particular $|d_i|\le15$, the offsets are $0$ and $2$, and the target intervals are $[0,1]$ or $\{0\}$. The finite wrap enumeration, exact intersections and matrix formula give a fixed finite payoff alphabet including $-1$. Scaling by three puts the alphabet in $\mathbb Z[\sqrt2]$ and preserves the four predicates at zero.

*Value, dimension and physical return.* Every physical word has $W(w)\le b(F_w(0))\le0$. At every horizon the preparation loops from physical $P$ keep the mean zero and $z\in[0,1]^2$, so their payoff is $-(z_1+z_2)/3\ge-2/3$. Thus $V=0$. The half-open preparation scores are dense in $[0,1]^2$, with $\sqrt2$ coefficient pair $(n,m)$ on using the two loops $n,m$ times. One tight path can visit every open rectangle infinitely often by successively advancing the two coordinates to the requested intervals at increasing counts. Inside the first valid transfer, $r=1$ and $b\mid6$ for either an increment or a zero branch at residue 1. Starting from seed $1+6h$, after $k$ loops at $L$ the coefficient pair is $(6h-bk,ak)$ for $0\le k\le6h/b$. This prefix can complete by continuing to $6h/b$ loops. Each fixed $k$ gives infinitely many points on a different horizontal line, so no finite union of affine lines covers the pairs. Choosing $k$ by density of $[\theta ak]$, then arbitrarily large $h$ by density of $[\theta(6h-bk)]$, gives density in the transfer square.

If the machine halts, simulate it, clear the first register at $C$ and take the designated return to $P$. The mean stays zero, and the terminal $z=0$ makes the final raw score exactly $(0,0,0)$. Conversely a positive word of payoff zero forces its final raw score to be zero, since its minimum is zero and its mean is nonpositive. Every step is then tight. The source and target squares force the initial and final phases to be $P$. A nonempty preparation-only word has a nonzero nonnegative displacement pair and cannot return to circle zero. Therefore a saturating word uses a return from $C$. From physical zero, any tight path to such a return or to the designated branch must start at $P$, complete the prelude from one of the allowed seeds and simulate the machine through $H$. All seeds represent the same initial counters. This proves (1) and (2) equivalent to halting and also works with Alice prescribed to start at $P$.

*Real cycles and periodic words.* A real tight closed walk using a return can be cyclically started just after that return at literal zero in $P$. Its next return forces halting by the physical argument. Without returns, a nonempty walk confined to one phase has a nonzero integer drift, either repetitions of one fixed nonzero drift or a nonnegative combination of the two $P$ drifts. It cannot close on the circles. A return-free cyclic walk using multiple phases has an instruction boundary. Indeed $P,X,Y,S$ progress toward the instructions, $H$ leads only to $C$, and each $L,R$ pair has its own entry and exit. Cutting at an instruction boundary decomposes the walk into completed transfers. Their strict increase on decoded positive integers precludes a return to the initial register. This proves (3) equivalent to halting for arbitrary real virtual inputs.

For an eventually periodic physical word, let $w$ be one period. Every projective output belongs to a common compact domain $D$ defined by the spread bound $\max A_i-\min A_i\le B$, where $B$ is the maximum difference in absolute value between two entries of one row of any edge matrix. Each column minimum differs from another column minimum by at most $B$, by comparison using the same row. The domain contains zero as well. For each $N$, the mean loss of $w^N$ is a continuous nonnegative function of the initial projective score in $D$. If its zero set is empty, compactness gives a strictly positive lower bound on the loss in every $N$-period block. The limiting upper payoff rate is then strictly negative, since the prefix is finite, the minimum is at most the mean, and the remaining edges have nonnegative loss. At optimal rate zero the nested zero sets thus have a common point. Its infinite tight trajectory repeats the same translation each period. Boundedness forces the total translation to be zero, so one period gives (3). Conversely, repeating a virtual tight closed walk keeps all its prefix payoffs bounded by periodicity of the score differences and constancy of the mean. The uniform comparison of starts transfers rate zero to physical zero. A finite connector can precede the repetitions for a prescribed Alice start. This establishes (4). A saturating physical word repeats with its own length as a period. An optimal period yields a tight closed walk that can be rotated just after a return to give a saturating physical word of the same length. These two implications prove the equality of the least lengths.

Enumerate finite words for (1) and (2) and evaluate the recurrence or guards exactly over $K$. A single zero word certifies the horizon maximum since all words have payoff at most zero. For (3) and (4), enumerate positive-length closed phase words of translation branches. Test zero total translation and intersect all guards pulled back by the prefix translations. This is an exact field computation even for singleton intersections, and it tests a period without searching for a physical preperiod. These procedures give recursive enumerability. The halting reduction gives completeness. A computable length bound on either minimum would decide halting by bounded enumeration. $\square$

## 9. 本批的来源、边界与核验

**文献表态。** Meyerovitch and Young [1] supply the graph conventions, the offline payoff in equation (6) and Question 6.1. The reduction in §8 uses the guarded realization of §2. The coefficient-line decision in §6 and the two-coordinate toll reduction in `q61-nondiscrete-two-coordinate-next/proof.txt` are local antecedents. [arXiv record](https://arxiv.org/abs/2603.21449) · [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

[5] Andrej Dudenhefner, *Certified Decision Procedures for Two-Counter Machines*, FSCD 2022, Definition 2 and Theorem 6. Definition 2 fixes the CM2 instruction semantics. Theorem 6 states undecidability using universality. [Paper](https://doi.org/10.4230/LIPIcs.FSCD.2022.16)

[6] Coq Library of Undecidability Proofs, `MM2_undec.v` and `MM2_HALTING_to_MM2_ZERO_HALTING.v`, for the mechanized many-one reduction chain underlying the hardness input. [MM2 halting](https://github.com/uds-psl/coq-library-undecidability/blob/master/theories/MinskyMachines/MM2_undec.v) · [Zero-counter reduction](https://github.com/uds-psl/coq-library-undecidability/blob/master/theories/MinskyMachines/Reductions/MM2_HALTING_to_MM2_ZERO_HALTING.v)

[7] Pascal Koiran, Michel Cosnard and Max Garzon, *Computability with low-dimensional dynamical systems*, gives background on simulation in bounded dimension. [Paper](https://doi.org/10.1016/0304-3975(94)90229-1)

**产地与核验。** The ordinary proof is from `q61-two-coordinate-decision.txt`, SHA-256 `92a2e92df669057d7ca90d203daf0a9ea323962c3f4c614e19738f3594481279`, approved by an independent Codex session via SSHX (`6b0aea3de35851761fa9cc11`). The research workspace preserves `consensus-rnd/sshx/6b0aea3de35851761fa9cc11/attempt-1/result.json` and `verification.log`. The Python 3 block between `BEGIN PYTHON` and `END PYTHON` in the proof source replays a 296-edge raw-zero return and its repetition, all four singleton lifts, a short offline enumeration, 25 preparation pairs, 25 transfer pairs, both nonzero residues modulo three and a search of 20 horizons for a nonhalting example. The independent audit also checked a 61-edge return for a normalized immediately terminal input. The general conclusions use the ordinary proof above.

**形式化范围。** The frozen Lean module `MeyerovitchYoungQ61AssignmentGuards` covers the complete-Bob endpoint recurrence and free-endpoint word payoff, assignment equality on closed guards, finite-walk telescoping with a supplied potential, and realization of bounded difference guards. The CM2 simulation, four attainment equivalences and witness-length conclusions in Theorem 8.1 are ordinary mathematical proofs. Lean formalization of Theorem 8.1 is outstanding.

**结果范围。** On this family $V=0\in K$ and for every $\tau\in K$ the closed comparison $V\ge\tau$ holds exactly when $\tau\le0$. Arbitrarily long tight walks already exist at $P$ on every input. The undecidable predicates require an exact finite payoff, a specified tight branch, a real tight cycle, or periodic optimality. Exact finite-time value recovery and field membership for general primitive games in Question 6.1 remain open. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 10. A return reward and undecidable differentiability

Use the unscaled game of Theorem 8.1. Let $R$ consist of the four guarded
$C\to P$ edges whose literal target is $z=0$. In particular, the
constant-matrix connector from $C$ to $P$ is unmarked. For a parameter
$\varepsilon\in\mathbb R$, put
$$
 M_e^\varepsilon(i,j)=M_e(i,j)+\varepsilon\mathbf{1}_{e\in R}.
$$
The graphs still have positive adjacency. Since $K=\mathbb Q(\sqrt2)$
contains $\mathbb Q$, every rational $\varepsilon$ gives a game with
payoffs in $K$. Let $V(\varepsilon)$ be the offline value of this game
in the convention of §2 and [1, equation (6)].
[Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)

**Theorem 10.1.** For every compiled CM2 instance, $V(\varepsilon)=0$
for $\varepsilon\le 0$, and $V'_+(0)$ exists in $[0,1]$. It is
positive exactly when the instance halts. On this effective family,
differentiability at zero is undecidable and nondifferentiability at
zero is recursively enumerable complete under computable many-one
reductions. The same classification holds for difference quotients
along rational parameters.

**Proof.** Write $F_w^\varepsilon$ for the composition of the
perturbed endpoint maps along a legal Alice walk $w$, and $r(w)$
for the number of its marked edge occurrences. Write $F_w=F_w^0$
and let $\mathbf{1}$ denote the all-ones score vector. A common
input shift commutes with each endpoint update by the minimum
formula of Definition 2.1. The matrix perturbation adds precisely
$\varepsilon\mathbf{1}_{e\in R}$ to every output coordinate of
edge $e$. Induction gives, for every real input score $A$,
$$
 F_w^\varepsilon(A)=F_w(A)+\varepsilon r(w)\mathbf{1},\qquad
 W_\varepsilon(w)=W_0(w)+\varepsilon r(w),
$$
where $W_\varepsilon(w)=\min_j F_w^\varepsilon(0)_j$ uses both
Bob endpoints free. The normalized trajectory and the unperturbed
tightness tests along it are therefore independent of $\varepsilon$.

For a positive horizon $n$, let $v_n(\varepsilon)$ be $1/n$
times the maximum of $W_\varepsilon(w)$ over all legal length-$n$
Alice walks with free endpoints. The maximum is over a finite
nonempty set. It is a maximum of affine functions with slopes
$r(w)/n\in[0,1]$ after normalization, so $v_n$ is convex,
nondecreasing and $1$-Lipschitz. For each fixed real $\varepsilon$
the costs are bounded and the exact-length connectors of §2 still
exist. Its value-limit argument thus applies to give
$V(\varepsilon)=\lim_{n\to\infty}v_n(\varepsilon)$. Pointwise
convergence preserves convexity, monotonicity and the Lipschitz
bound.

At every horizon §8 supplies a tight physical word of unmarked
preparation loops at $P$ with payoff at least $-2/3$. This
gives $V(\varepsilon)\ge0$ at every parameter. Every unperturbed
word has nonpositive payoff by the mean bound of §8. Hence the
exact shift gives $V(\varepsilon)=0$ for $\varepsilon\le0$.
Convexity makes $V(\varepsilon)/\varepsilon$ nondecreasing on
$\varepsilon>0$, and the Lipschitz bound places it in $[0,1]$.
Thus its limit as $\varepsilon\downarrow0$ exists and is the right
derivative. The left derivative is zero.

If the instance halts, §8 gives a positive-length tight word $u$
from $P$ back to $P$ that traverses the designated return and
satisfies $F_u(0)=0$. If $p=|u|$, then $F_{u^k}(0)=0$ and
$W_\varepsilon(u^k)=k\varepsilon r(u)$. Maximizing at horizons
$kp$ and using the value limit gives
$V(\varepsilon)\ge\varepsilon r(u)/p$ for $\varepsilon\ge0$.
In particular $V'_+(0)\ge 1/p>0$.

Suppose the instance does not halt. In a tight unperturbed walk
from any real virtual input, the first marked edge ends at $P$
with projective score zero. Its raw score is a constant vector,
so shift equivariance gives the same tightness and normalized
trajectory on the suffix as starting from physical zero at $P$.
The prelude and completed-passage analysis of §8 then forces
halting if the suffix takes another marked edge. Thus every such
tight walk has at most one mark.

Let $B=\max_{e,i,j,k}|M_e(i,j)-M_e(i,k)|$, and take the compact
set of normalized triples
$$
 D=\{A\in\mathbb R^3:A_0=0,\ \max_j A_j-\min_j A_j\le B\}.
$$
It contains zero. Comparing two output column minima using a row
that minimizes one of them gives output spread at most $B$ from
any input. The same bound holds for the perturbed matrices because
the row differences are identical. Consequently every block of a
physical walk starts at a score whose normalization belongs to $D$.

Fix $N\ge1$. For each legal length-$N$ walk $w$ with
$r(w)\ge2$, the unperturbed mean loss
$L_w(A)=b(A)-b(F_w(A))$ is continuous on $D$. It is a sum of
nonnegative step losses by §8, and zero would make the whole walk
tight. Hence $L_w>0$ on $D$, including its boundary and inputs
that need not be physically reachable. If there are walks of this
kind, their finite collection has a common attained positive
minimum $\ell_N=\min_{w,\,A\in D} L_w(A)$. For
$0\le\varepsilon\le\ell_N/N$ each such block has perturbed mean
increment $\varepsilon r(w)-L_w(A)\le0$. The loss can be evaluated
at the normalized block input because it is invariant under common
score shifts. A block with at most one mark has mean increment at
most $\varepsilon$. If the collection is empty, that latter bound
holds for every full block at every $\varepsilon\ge0$.

Starting at raw zero, split any length-$n$ Alice walk into
$\lfloor n/N\rfloor$ full blocks and a remainder of $n\bmod N$
edges. Each remainder edge contributes at most $\varepsilon$ to the mean.
The terminal minimum is bounded by the terminal mean, so uniformly
over all legal walks the payoff is at most
$\varepsilon(\lfloor n/N\rfloor+n\bmod N)$. Maximizing, dividing
by $n$, and taking the limit gives
$0\le V(\varepsilon)\le\varepsilon/N$ on a positive right-hand
interval for each $N$. Consequently $V'_+(0)=0$.
Both one-sided limits also hold on restriction to rational
parameters.

The compiler in §8 followed by the marking of $R$ is computable.
It reduces CM2 halting to nondifferentiability and CM2 nonhalting
to differentiability. In the other direction, detect marks from the
matrix slopes and identify $P$ as their common target. Enumerate
positive-length walks from $P$ back to $P$ with a mark and check
$F_w(0)=0$ over $K$.
Each check is exact by field arithmetic and order comparison.
The halting case supplies such a word. Any such word has zero total
unperturbed mean loss and is tight, so its marked return forces
halting by §8. This search semidecides nondifferentiability and
reduces it to the halting of the search program. The CM2 hardness
input and its many-one reductions are those cited in §9, [5, Definition
2 and Theorem 6] and [6].
[CM2](https://doi.org/10.4230/LIPIcs.FSCD.2022.16) ·
[MM2 halting](https://github.com/uds-psl/coq-library-undecidability/blob/master/theories/MinskyMachines/MM2_undec.v) ·
[Zero-counter reduction](https://github.com/uds-psl/coq-library-undecidability/blob/master/theories/MinskyMachines/Reductions/MM2_HALTING_to_MM2_ZERO_HALTING.v)

The ordinary proof above concerns response at the known value
$V(0)=0$. For general primitive games, the questions of exact
value computation at a single input and membership of that value
in $K$ remain open [1, Question 6.1].
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 11. 来源与形式化范围

The return-reward proof uses the construction and sources in §§8–9. An independent Codex CLI review through SSHX verified Theorem 10.1, including the projective reset at arbitrary virtual scores and the finite certificate for recursive enumerability. The Lean result proves the shift of the physical free-endpoint word payoff and the compact finite-block estimate. The equivalence with CM2 halting in Theorem 10.1 has an ordinary mathematical proof.

## 追加锚（本行以下为增补区）

## 12. Matching quadratic bounds for the return reward

**Theorem 12.1.** Use the unscaled compiler of §8 with reward $e$ on
all four guarded returns $C\to P$ as in §10. Suppose the run from two
zero counters never halts, but the instruction graph has a directed
path from $q_0$ to Halt. This graph includes every instruction outcome
regardless of the counter test. Choose any such path of $h$ arrows and
one compiled transfer row per arrow, with left-loop strides $b_i$.
Set
$$
 R_b=\frac{3+3b}{2},\qquad m=2h+1,\qquad
 S=\sum_{i=1}^h R_{b_i}+(h+1)R_1,\qquad \Lambda=3h+6+2mS.
$$
With $D=9$ and $C_*=96$, for every real $0<e\le1$,
$$
 \frac{e^2}{2\Lambda}\ \le\ V(e)\
 \le\ \frac{3D^2C_*}{4}e^2=5832e^2 .
$$
Thus $V(e)=\Theta(e^2)$ as $e\downarrow0$. The bounds hold with free
Alice endpoints and with Alice prescribed to start at $P$. The upper
bound is uniform over all nonhalting instances of the unscaled compiler,
including those with Halt unreachable in the instruction graph.

**Proof.** Alice chooses the entire legal walk $w$ first. Bob has all
nine transitions and both his endpoints are free. The unperturbed
scores start at $A=0$ and update on an edge $f$ by
$F_f(A)_j=\min_i(A_i+M_f(i,j))$. By splitting Bob's path at its last
edge this gives the minimum for each final state. The reward adds
$e$ to all nine entries of each marked matrix. If $F_w$ is the
composition in play order and $r(w)$ counts the marked occurrences, then
$$
 F_w^e(A)=F_w(A)+e\,r(w)\mathbf1,\qquad
 W_e(w)=\min_j F_w^e(0)_j .
$$
Each map is monotone and commutes with common shifts, which proves the
reward identity and sup-norm nonexpansiveness. The value is the limit
of $H_T(e)/T$, where $H_T(e)=\max_{|w|=T}W_e(w)$ over legal Alice
walks with free endpoints. The largest absolute difference $B$ between
two entries in one row of any matrix bounds the spread
of every step output, also with reward. A prefix of length $s$ thus
has every score at most $H_s(e)+B$. Comparing its suffix to a
constant start gives $H_{s+t}(e)\le H_s(e)+H_t(e)+B$. Subadditivity
gives the limit, which is finite by bounded entries. The unmarked
constant $-1$ connector from $P$ to any phase gives
$H_{T+1}^P(e)\ge H_T(e)-1$, where $H_T^P$ prescribes the start at
$P$. Since $H_T^P(e)\le H_T(e)$, both limits agree.

Write $\mu(A)=\sum_j A_j/3$ and $z=(A_1-A_0,A_2-A_0)$. On a guarded
branch of §8, the columns have shifts $a_j=\eta_j-(\eta_1+\eta_2)/3$,
with $\eta_0=0$, and residual matrix
$$
 M_f(i,j)-a_j=
 \begin{pmatrix}0&u_1&u_2\\-l_1&0&1\\-l_2&1&0\end{pmatrix}_{ij}.
$$
The diagonal deficits $d_j=A_j+a_j-F_f(A)_j$ are nonnegative and the
mean loss $\ell_f(A)=\mu(A)-\mu(F_f(A))$ is $\sum_jd_j/3$. The diagonal
comparisons give zero loss exactly on $[l_1,u_1]\times[l_2,u_2]$,
since the additional constraint $|z_1-z_2|\le1$ holds in the source
square. On the guard the update is $A\mapsto A+a$. A connector
sends $A$ to $(\min_j A_j-1)\mathbf1$ and loses at least $1$ in mean.
Thus the unperturbed losses telescope, and if their sum is $L$,
then $W_e(w)\le er(w)-L$.

*Upper bound.* A word from phase $P$ and raw zero containing a mark
has strictly positive total loss. Otherwise every step is tight
and the prefix to the first mark uses no connectors. The prelude
starts the simulation at $(1+6k,0)$ in integer register notation,
with $k\in\mathbb Z_{\ge0}$. In a completed row $(b,a,r,s)$ the first cut after
$j$ left loops forces input $bj+r$. The second cut forces exactly
$aj$ right loops, giving output $aj+s$. This follows from
injectivity of $n\mapsto[(\sqrt2-1)n]$ on the integers. The rows
implement $n\mapsto5pn$, $5n/p$, or $5n$ with the exact residue
test. The valuations at $2$ and $3$ therefore simulate the run
from zero counters for every allowed seed. A tight first mark
requires reaching Halt, contrary to nonhalting.

For a length-$n$ word from raw zero, every final score is an
attained sum of $n$ entries in $\tfrac13\mathbb Z[\sqrt2]$, so
$x=\mu(F_w(0))$ lies in $\tfrac19\mathbb Z[\sqrt2]$. Write $*$ for
quadratic conjugation. A retained branch of integer displacement
$v$ and wrap $k$ has $|\theta v_i-k_i|\le1$ for $\theta=\sqrt2-1$,
and $|v_i|\le15$. The phase offset changes by at most $2$, so
$|\eta_i^*|\le3+30\sqrt2<48$. Each guard endpoint is in $[0,3]$
with $\sqrt2$ coefficient $0$ or $-v_i$, so every residual entry
has conjugate of absolute value at most $48$. The absolute
coefficients in each $a_j$ sum to at most $1$, which gives
$|M_f(i,j)^*|\le96=C_*$, also on the connectors. Hence
$|x^*|\le C_*n$, and for $x\ne0$ the nonzero integer norm of
$Dx$ gives
$$
 |x|\ge c_*/n,\qquad c_*=\frac1{D^2C_*}.
$$

For any marked edge let $U$ be the mean-zero score at its singleton
guard, so $F_f(U)=0$. At $U$, rows $0$ and $j$ tie in both columns
$0$ and $j$ for $j=1,2$. With $u=A-U$ these comparisons at $A$ give
$d_0\ge u_0-u_j$ and $d_j\ge u_j-u_0$. Thus
$\max u-u_0\le\max(d_1,d_2)$ and $u_0-\min u\le d_0$, so
$\max u-\min u\le\sum_j d_j=3\ell_f(A)$. Comparing $A$ with
$U+\min(u)\mathbf1$ and $U+\max(u)\mathbf1$ confines the output to
that interval in every coordinate. Centering three coordinates
costs at most two thirds of their spread, giving
$$
 \|F_f(A)-\mu(F_f(A))\mathbf1\|_\infty\le 2\ell_f(A).
$$

For $r=r(w)\ge2$, take the $r-1$ disjoint blocks after each mark
through the next one. Let $n_i$ be the block length, $B_i$ its
actual loss and $\ell_i$ the loss on its preceding mark. Each
block starts at $P$. From raw zero it loses at least $c_*/n_i$ by
the norm bound and strictness. Its actual centered input has
norm at most $2\ell_i$, so nonexpansiveness gives
$B_i+2\ell_i\ge c_*/n_i$. Both $\sum_i B_i$ and $\sum_i\ell_i$
are at most $L$. Since $\sum_i n_i\le T$, Cauchy–Schwarz gives
$L\ge\gamma(r-1)^2/T$ with $\gamma=c_*/3$. The same bound holds
for $r=1$. For $r\ge1$ and $e\ge0$, completing the square gives
$$
 W_e(w)\le er-\gamma(r-1)^2/T\le e+Te^2/(4\gamma).
$$
Words without marks have nonpositive payoff. Dividing by $T$ and
taking the value limit proves the upper bound even with free starts.

*Lower bound.* A rotation of stride $\pm b\theta$ can hit within
circle distance $\delta>0$ of zero from any start in at most
$R_b/\delta$ forward steps. To see this, put $\beta=b\theta$ and
$\kappa_b=(1+3b)^{-1}$. For $q\ge1$ and $p\in\mathbb Z$,
$|q\beta-p|\ge\kappa_b/q$. If the error is at most $1$, its
conjugate is bounded by $1+2\sqrt2 bq\le(1+3b)q$, and the
nonzero integer norm gives the claim. Larger errors already
satisfy it. Pigeonholing $Q+1$ orbit points gives
$1\le q\le Q$ and $|q\beta-p|\le1/Q$. In lowest terms $p'/q'$
the error still satisfies $|q'\beta-p'|\le1/Q$, so
$q'\ge\kappa_b Q$. For $0\le j<q'$ the orbit points $[j\beta]$
are within $1/Q$ of the corresponding uniform grid points
$[jp'/q']$. The covering radius is therefore at most
$1/(2q')+1/Q\le R_b/Q$, also after translation or reflection.
Taking $Q=\lceil R_b/\delta\rceil$ gives a hit in at most
$Q-1\le R_b/\delta$ steps.

Set $\delta=e/(2m)$. Starting at $P$ and raw zero, use the four
prelude edges to reach $q_0$ at $([\theta],0)$ on the circles.
In each chosen row, take the tested entry, run the left loop
until circle 1 is within $\delta$ of zero, and move its lift to
the nearer endpoint before taking the first exit. Run the right
loop until circle 2 is within $\delta$ of zero, then make the
same correction there before the second exit. This restores
circle 2 to zero for the next row. At Halt take the exit to $C$,
use the cleanup loop on circle 1, correct its lift once and
take the mark with literal output $z=0$. Every transition is
tight on the corrected trajectory. For permitted local lifts
$t,t'\in[0,1]^2$, the integer wrap $k_i=t_i+\theta v_i-t_i'$
satisfies $|k_i|\le |v_i|+1$. The compiler keeps both tested
endpoints and every nonempty closed pullback, so all the
chosen branches exist.

The corrected trajectory has mean zero and ends at raw zero.
Its lift corrections change one component of $z$ by at most
$\delta$ each. The corresponding mean-zero score is
$(-z_1-z_2,\,2z_1-z_2,\,2z_2-z_1)/3$, so each correction changes
it by at most $2\delta/3$ in sup norm. The legal physical word
uses the same matrices from raw zero with no corrections.
Nonexpansiveness bounds its final error by $m\delta$. Its single
reward gives every final score at least $e-m\delta=e/2$.
Monotonicity and shift equivariance give a payoff of at least
$ke/2$ after $k$ repetitions. The length $N$ of the word satisfies
$$
 N\le 3h+6+S/\delta=3h+6+2mS/e\le\Lambda/e .
$$
Here the fixed edges are four prelude edges, three per transfer,
the Halt exit and the return. The loop bounds contribute
$R_{b_i}+R_1$ per transfer and $R_1$ for cleanup, divided by
$\delta$. The value limit at multiples of $N$ gives
$V(e)\ge e/(2N)\ge e^2/(2\Lambda)$. $\square$

**Nonhalting example.** Let $q_0$ test counter 1, loop back to itself
on zero, and decrement and jump to Halt on a positive input.
The zero-counter run stays at $q_0$, while its positive row
$(2,5,2,5)$ gives a one-arrow path. Here $h=1$, $m=3$, $S=21/2$,
and $\Lambda=72$, giving $e^2/144\le V(e)\le5832e^2$ for
$0<e\le1$. At $e=1/10$, use 14 left loops, no right loops and five
cleanup loops. With half-open target lifts, the tested lifts
just before the two corrections are $13-29\theta$ and
$70\theta-28$, both within $1/60$ of $1$. Cleanup reaches zero
exactly and selects the mark with $z=(2,2)$. In the actual
min-plus recurrence the score after the 27-edge prefix,
multiplied by $3$, is $(177,183,183)-128\sqrt2\,\mathbf1$.
The last matrix, multiplied by $3$ before reward, is
$$
 \begin{pmatrix}4&4&4\\-2&-2&1\\-2&1&-2\end{pmatrix}.
$$
Thus the 28-edge word returns to $P$ with every rewarded score
equal to $(1813/10-128\sqrt2)/3>1/20$.

**Proposition 12.2 (Positivity).** If Halt is reachable in the
instruction graph, $V(e)>0$ exactly for $e>0$. If Halt is
unreachable, then for every real $e\ge0$,
$$
 V(e)=\max\{0,(e-5/3)/2\}.
$$
For every instance $V(e)=0$ for $e\le0$. These statements also
hold with the start prescribed at $P$.

**Proof.** Unmarked preparation loops give rate zero, and the
nonnegative losses give the upper bound zero for $e\le0$.
When Halt is reachable, the lower-bound construction works for
$0<e\le1$ regardless of the actual run. Every word has
nonnegative reward slope, so positivity extends to all $e>0$.

When Halt is unreachable, each block between consecutive marks
must use a connector to get from $P$ to $C$. Its last connector
lands outside $P$, since otherwise the guarded suffix would give
a path from $P$ to $C$ without connectors. The connector costs
at least $1$ in mean and leaves a constant score. The next edge
is guarded in $[2,3]^2$. On a constant input its column-$0$
deficit is $\max(l_1,l_2)\ge2$, giving a further loss of at least
$2/3$ in mean. The blocks are disjoint, and each has length
at least two since $P\ne C$. For $r\ge1$ and $e\ge0$ this gives
$W_e(w)\le e+(r-1)(e-5/3)\le e+(T/2)\max\{0,e-5/3\}$.
Words without marks have payoff at most zero. For equality
in the limiting bound, take the constant $-1$ connector $P\to C$
followed by the mark with guard $z=(2,2)$. The displayed matrix
for that mark has unscaled column minima $-2/3$. The two-edge
word sends raw zero to $(e-5/3)\mathbf1$. Its repetitions give
rate $(e-5/3)/2$, and the preparation loops give rate zero.
$\square$

The ordinary proofs use q61-quadratic-false-return.txt and the
compiler and marking in q61-two-coordinate-decision.txt and
q61-return-reward-response.txt (§§8, 10). Rational $e$ keeps
the payoffs in $\mathbb Q(\sqrt2)$. Exact finite-time
computation of the original value and membership in
$\mathbb Q(\sqrt2)$ remain open for general primitive inputs in
Meyerovitch–Young Question 6.1.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 13. Exact values after global resets

In the unscaled compiler of §8, replace the four marked $C\to P$
matrices of §10. For the mark with guard $(q_1,q_2)\in\{2,3\}^2$,
put $q=(0,q_1,q_2)^{\mathsf T}$ and $\bar q=(q_1+q_2)/3$.
Use the rank-one matrix
$$
 R_q=(\bar q\mathbf1-q)\mathbf1^{\mathsf T},
 \qquad R_q(i,j)=\bar q-q_i,
$$
and add the reward $e$ to each entry of each marked matrix. Write
$\widetilde V(e)$ for the resulting offline value with both Bob
endpoints free, as in [1, equation (6)].
[Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)

**Theorem 13.1 (Exact evaluation with global resets).** For every
compiler instance and every supplied $e\in K=\mathbb Q(\sqrt2)$,
$\widetilde V(e)$ belongs to $K$ and is computable exactly in finite
time. The closed threshold $\widetilde V(e)\ge\tau$ is decidable for
$\tau\in K$. For every real $e$ with $\widetilde V(e)>0$, a legal
periodic word from $P$ attains the optimum from physical zero.
Prescribing the Alice start at $P$ gives the same value as free
endpoints. Differentiability at zero is undecidable on this family.

**Proof.** For any real score $A$, the reset and its mean loss satisfy
$$
 F_{R_q}(A)=\bigl(\bar q+\min_i(A_i-q_i)\bigr)\mathbf1,\qquad
 \mu(A)-\mu(F_{R_q}(A))=\operatorname{mean}_i(A_i-q_i)-\min_i(A_i-q_i)\ge0 .
$$
Equality holds exactly when $A_i-q_i$ is constant, equivalently when
$(A_1-A_0,A_2-A_0)=(q_1,q_2)$. On that guard the output is
$\mu(A)\mathbf1$, just as for the original singleton matrix. Every
permutation sum of $R_q$ is zero. The original and reset maps can
differ off the guard. For $q=(0,2,2)^{\mathsf T}$ and $A=(0,0,2)$ the
original output is $(-2/3,-2/3,1/3)$ and the reset output is
$(-2/3,-2/3,-2/3)$. Thus the tight transitions of §8 agree pointwise,
and every modified mark produces a scalar score on every input.
Alice may choose any graph edge at its source phase. Guards
characterize zero unperturbed mean loss.

Let $\mathcal S$ be the legal words from $P$ whose first mark is
their last edge. Each $s\in\mathcal S$ ends at $P$. Compute its
physical unperturbed score $F_s(0)$ by composing the actual min-plus
updates from raw zero. The mean losses telescope by §12 and the
reset identity above, so $F_s(0)=-\ell_s\mathbf1$ with $\ell_s\ge0$.
The reward adds $e$ to this scalar, and shift equivariance gives
the same gain $e-\ell_s$ from every scalar start. For all real $e$,
$$
 \widetilde V(e)=\max\left\{0,\ \sup_{s\in\mathcal S}
                                      \frac{e-\ell_s}{|s|}\right\}.
$$
Indeed, repetition of $s$ gives its exact rate, with bounded payoff
error from the final partial copy at arbitrary horizons. Unmarked
tight preparation loops have payoff at least $-2/3$ at every horizon.
For the upper bound, the prefix through the first mark gains at most
$e$ in mean and ends at $P$ with a scalar score even with a free
Alice start. Each subsequent complete segment has its exact scalar
gain and the unmarked suffix cannot increase the mean. The terminal
minimum is at most the mean, so the length-$T$ payoff is at most
$\max(e,0)$ plus $T$ times the displayed right-hand side. A word
with no marks has nonpositive payoff. These bounds give the formula
and in particular $\widetilde V(e)=0$ for $e\le0$.

Use the finite instruction graph that includes both outcomes of
each counter test. If Halt is unreachable from the initial
instruction, every segment uses a connector and its last connector
lands outside $P$. A guarded path from $P$ to $C$ would trace an
instruction path to Halt. The connector loses at least $1$ and
leaves a scalar score. The next ordinary guarded edge in $[2,3]^2$
has column-$0$ diagonal deficit at least $2$ on scalar input, as
in Proposition 12.2. If the next edge is the reset, its loss is
$\max(q_1,q_2)-\bar q\ge2/3$. Hence every segment loses at least
$5/3$ and has length at least two. The constant $-1$ connector
$P\to C$ followed by the $(2,2)$ reset attains both bounds. The
formula reduces to $\widetilde V(e)=\max\{0,(e-5/3)/2\}$.

If Halt is reachable, choose an instruction path of $h$ arrows
and a compiled transfer row of left-loop stride $b_i$ per arrow.
Use the quantitative rotation bound and the corrected trajectory
of Theorem 12.1, with
$$
 R_b=(3+3b)/2,\qquad m=2h+1,\qquad
 S=\sum_{i=1}^h R_{b_i}+(h+1)R_1,\qquad \Lambda=3h+6+2mS.
$$
For $e>0$ put $e'=\min(e,1)$ and $\delta=e'/(2m)$. The prelude,
transfer loops and cleanup use at most $m$ lift corrections, each
of size at most $\delta$. The closed lifts give exact guards along
the corrected trajectory, and the reset sends its last mean-zero
guard score to raw zero. The same edge word from physical zero uses the actual
matrices. Sup-norm nonexpansiveness bounds its final error by
$m\delta$, as each one-coordinate lift correction changes the
mean-zero score by at most $2\delta/3$. Thus the segment has
$\ell_s\le e'/2$ and $|s|\le3h+6+S/\delta\le\Lambda/e'$. This uses
the instruction path for either outcome of the actual run and
gives rate at least $ee'/(2\Lambda)>0$.

Every longer segment with $|s|>\lceil2\Lambda/e'\rceil$ has rate
at most $e/|s|<ee'/(2\Lambda)$. The exact algorithm returns zero for
$e\le0$, uses the two-edge formula when Halt is unreachable, and
otherwise enumerates $\mathcal S$ through this finite cutoff.
It takes the maximum of zero and the physical segment rates.
The matrix entries, scores and rates are in $K$, and ordered
arithmetic on rational pairs computes the comparisons and ceiling
exactly. A maximizing segment repeats optimally whenever the value
is positive. For the closed comparison, $\tau\le0$ always qualifies.
For $\tau>0$ the comparison holds exactly when $e>0$ and a segment
of length at most $\lfloor e/\tau\rfloor$ satisfies
$\ell_s+\tau|s|\le e$, including equality.

The left derivative at zero is zero. By the tight simulation of §8,
a zero-loss segment exists exactly when the machine halts. In that
case let $p_\ast$ be the shortest such segment length. The finitely
many shorter segments all have positive loss, so for sufficiently
small $e>0$ their rates are nonpositive. Every segment of length at
least $p_\ast$ has rate at most $e/p_\ast$, which a zero-loss segment
of length $p_\ast$ attains. Thus $\widetilde V(e)=e/p_\ast$ near zero on the right and
$\widetilde V'_+(0)=1/p_\ast$. If the machine never halts, for any
$L\ge1$ all segments of length at most $L$ have positive loss.
For sufficiently small $e>0$ they have nonpositive rate, and
$0\le\widetilde V(e)\le e/(L+1)$. Hence
$\widetilde V'_+(0)=0$, so differentiability is equivalent to
nonhalting. $\square$

The exact algorithm uses the scalar outputs of the four replacement
matrices. Exact finite-time evaluation and field membership for general
primitive games remain open in Meyerovitch and Young,
arXiv:2603.21449v1, Question 6.1.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 14. Linear response and finite inter-mark reduction for the original matrices

Use the unscaled compiler of §8 and reward $e$ on the four original
singleton returns $C\to P$ of §10. Write $K=\mathbb Q(\sqrt2)$ and
let $\mathcal R$ denote these marked edges. The constant $-1$ connectors
are unmarked. Alice chooses an entire legal word $w$ before Bob
minimizes. Bob has all nine transitions on the states $0,1,2$ and
both his endpoints are free. Thus the physical initial score is
$A=0$, and the actual min-plus update is

$$
 F_f^e(A)_j=\min_i(A_i+M_f(i,j)+e\mathbf1_{\mathcal R}(f)),\qquad
 W_e(w)=\min_j F_w^e(0)_j .
$$

Here $F_w^e$ composes the updates in play order, $F_w=F_w^0$,
and $r(w)$ counts marked occurrences. Put
$\mu(A)=\sum_j A_j/3$ and $L_w(A)=\mu(A)-\mu(F_w(A))$.
Monotonicity and common-shift equivariance imply sup-norm
nonexpansiveness for every word. They also give
$F_w^e(A)=F_w(A)+er(w)\mathbf1$. The zero-sum diagonal shifts of
guarded matrices and the connector update
$A\mapsto(\min A-1)\mathbf1$ give nonnegative unperturbed mean loss
on every input. The losses telescope along the actual trajectory, so
$W_e(w)\le er(w)-L_w(0)$.

Set $B=\max_{f,i,j,l}|M_f(i,j)-M_f(i,l)|$. Comparing two column
minima through a row minimizing one column gives
$\operatorname{osc}(F_f^e(A))\le B$. For
$H_T(e)=\max_{|w|=T}W_e(w)$ with free Alice endpoints, the prefix
score at time $s\ge1$ is coordinatewise at most $(H_s(e)+B)\mathbf1$.
Hence $H_{s+t}(e)\le H_s(e)+H_t(e)+B$. Subadditivity and bounded
entries give the finite limit $V(e)=\lim_{T\to\infty}H_T(e)/T$.
The connectors give $H_{T+1}^P(e)\ge H_T(e)-1$ and
$H_T^P(e)\le H_T(e)$, where the superscript prescribes Alice's
start at $P$ with free terminal phase. Both limits agree.

**Theorem 14.1 (Exact linear window).** Suppose the machine halts.
Let $p_\ast$ be the shortest length of a legal $P$-to-$P$ word
from raw zero with one mark, on its last edge, and zero unperturbed
total mean loss. Put

$$
 c=\frac{1}{9^2\cdot96\max(1,p_\ast-1)}.
$$

For every real $0\le e\le c/3$,

$$
 V(e)=\frac{e}{p_\ast},\qquad V'_+(0)=\frac{1}{p_\ast}.
$$

The interval and a witnessing word are computable on the halting
branch by exact arithmetic in $K$.

**Proof.** The halting witness of §8 supplies a tight return with
a single final mark. Every zero-loss word has zero loss at each
step, so its final mark sends the projective score to zero and
preserves its zero mean. Its terminal raw score is zero.

For any eligible shorter word of length $n<p_\ast$, minimality
gives positive loss from zero. By the entry and conjugate bounds
of §12, each terminal coordinate is an attained sum of $n$ entries
in $\tfrac13\mathbb Z[\sqrt2]$. Its mean $y$ lies in
$\tfrac19\mathbb Z[\sqrt2]$ and its quadratic conjugate satisfies
$|y^\ast|\le96n$. The nonzero integer norm of $9y$ gives
$|y|\ge1/(9^2\cdot96n)\ge c$. Thus every such word has zero-start
loss at least $c$.

At a marked edge with guard $q=(q_1,q_2)\in\{2,3\}^2$, let $U$
be the mean-zero score with differences $q$. Its column shifts are
$-U_j$. At $U$ the three diagonal candidates, all candidates
in row 0 and all candidates in column 0 equal zero. The remaining
two candidates are nonnegative since $|q_1-q_2|\le1$. For arbitrary
$A$, put $v=A-U$ and $d_j=A_j-U_j-F_f(A)_j$. These deficits are
nonnegative and sum to $3\ell$, where $\ell$ is the mark's mean loss.
The row and column ties give $v_0-v_j\le d_0$ and
$v_j-v_0\le d_j$ for $j=1,2$. Consequently
$\operatorname{osc}(v)\le d_0+\max(d_1,d_2)\le3\ell$.
Monotonicity confines all output coordinates to
$[\min v,\max v]$. A triple differs from its mean by at most two
thirds of its spread, so

$$
 \|F_f(A)-\mu(F_f(A))\mathbf1\|_\infty\le2\ell.
$$

Consider a physical length-$T$ word with $r\ge1$ marks and total
unperturbed loss $L$. Each complete segment after one mark through
the next has exactly one final mark. Call it short if its length
is less than $p_\ast$, and let $m$ count short segments. For a
short segment let $L_i$ be its actual loss and $\ell_i$ the loss
on its preceding mark. Centering the preceding mark's output at
its mean, the displayed estimate and nonexpansiveness give
$|L_i-L_{w_i}(0)|\le2\ell_i$. Hence $L_i+2\ell_i\ge c$.
The short segments are disjoint and the preceding marks are
distinct. Each of the two sums of losses is at most $L$, even
when a preceding mark is itself in an earlier segment. Thus

$$
 cm\le3L,\qquad p_\ast(r-1-m)\le T .
$$

The initial mark contributes at most $e$ and the final unmarked
suffix cannot increase the mean. Including words without marks,
for which the payoff is at most zero, we obtain for $0\le e\le c/3$

$$
 W_e(w)\le e+(e/p_\ast)T+em-L\le e+(e/p_\ast)T .
$$

A shortest tight word returns raw zero to $e\mathbf1$ under reward.
Its $k$-fold repetition has payoff exactly $ke$ at time $kp_\ast$.
The common value limit gives the claimed equality for both Alice
start conventions. Enumerating one-mark words by length and
testing their unperturbed mean exactly terminates on the halting
branch. The positive finite minimum of the shorter losses, when
such words exist, can replace $c$. $\square$

Together with §12 this yields the small-reward classification for
the original matrices. For $e\le0$ the value is zero, by the
tight preparation loops and nonnegative losses. On nonhalting
instances with Halt reachable in the instruction graph including
both outcomes of tests, $e^2/(2\Lambda)\le V(e)\le5832e^2$ for
$0<e\le1$, with $\Lambda$ as in Theorem 12.1. If Halt is graph-unreachable,
$V(e)=\max\{0,(e-5/3)/2\}$ for $e\ge0$. In both nonhalting cases
the right derivative at zero is zero.

**Theorem 14.2 (Effective all-horizon cap).** Fix $e\in K$ with
$e>0$. Suppose a legal $P$-to-$P$ word $u$ has length $p$, with one
mark on its last edge and a certified gain
$\min F_u^e(0)\ge g>0$, where $g\in K$. Choose an unmarked
preparation loop at $P$ with map $R$ and define

$$
 B_0=\max_{0\le r<p}\max(0,-\min R^r(0)),\qquad
 k_\ast=\min\{k\in\mathbb Z_{\ge0}:kg\ge e+2B+B_0\},\qquad
 D=\max(2p-1,pk_\ast-1).
$$

Let $H_T^{\rm cap}(e)$ restrict each complete segment between
consecutive marks to length at most $D$, leaving the prefix
through the first mark and the suffix after the last mark unrestricted.
Then $H_T^{\rm cap}(e)=H_T(e)$ for every $T\ge1$. The equality
also holds with prescribed Alice endpoints whenever the horizon
is feasible. The cap is effective in $K$.

**Proof.** Each original inter-mark segment $s$ starts and ends
at $P$. At a physical mark boundary the input $A$ has spread
at most $B$. Since there is one mark, the terminal mean is
at most $\mu(A)+e$ and the terminal spread is at most $B$. Thus

$$
 \max F_s^e(A)\le\min A+e+2B.
$$

The same bound holds for arbitrary finite $A$ at $P$. The first
edge out of $P$ is unmarked. Its row means are at most $2/3$,
since its guarded residual has row sums at most $2$ and the
column shifts sum to zero, or it is a constant $-1$ connector.
Comparing all columns with a row realizing $\min A$ bounds
the first output mean by $\min A+2/3$. Subsequent steps add
at most $e$ in mean. The full-square identity branch $P\to X$
has row-0 column difference $3$, so $B\ge3$. The terminal
spread bound gives the displayed inequality. This row argument
also applies when just one initial coordinate is finite and the
others are $+\infty$.

By monotonicity and shift equivariance
$F_u^e(A)\ge(\min A+g)\mathbf1$ and
$\min R^r(A)\ge\min A-B_0$ for $0\le r<p$.
For a segment of length $n=kp+r\ge pk_\ast$, with $0\le r<p$,
replace it by the legal word $R^r u^k$ of the same length and
Alice endpoints, where $R^r$ denotes the $r$ loop edges. Its
terminal score is coordinatewise at least

$$
 (\min A+kg-B_0)\mathbf1
 \ \ge\ (\min A+e+2B)\mathbf1 .
$$

Every subsequent update preserves this domination. Because
$k_\ast\ge1$, the new pieces have lengths $p+r\le2p-1$ and $p$
for the remaining copies. Unreplaced pieces have length at most
$pk_\ast-1$. Replacing all sufficiently long original inter-mark
pieces in a maximizing word therefore gives a capped word with
at least the original payoff. Inclusion gives equality. The
one-finite-coordinate comparison also gives entrywise domination
of the corresponding Bob product matrices. $\square$

On the halting branch a tight return supplies $g=e$. The
construction of §12 supplies a positive return whenever Halt is
graph-reachable, using $e'=\min(e,1)$ and $g=e'/2$, since increasing
the reward adds $e-e'$ to every coordinate of a one-mark product.
For graph-unreachable Halt, Proposition 12.2 gives the exact
value directly, and the two-edge return supplies positive gain
when $e>5/3$.

**Counterexample to the cap $2p-1$.** Take the machine that
increments counter 1 once and jumps to Halt. Use $e=7/4$.
The original unperturbed mark at guard $(2,2)$ has matrix

$$
 \frac13\begin{pmatrix}4&4&4\\-2&-2&1\\-2&1&-2\end{pmatrix}.
$$

Its column minima are $-2/3$. The constant $-1$ connector
$P\to C$ followed by this mark gives $p=2$ and $g=1/12$,
with terminal score $(1/12)\mathbf1$.

The exact replay uses the four prelude edges
$P\to X\to Y\to S\to I$ with seed $1$, the three transfer
edges $I\to L\to R\to H$ of row $(1,10,1,10)$ with no internal
loops, the edge $H\to C$, ten cleanup loops and the $(2,2)$
mark. The first register takes the successive values
$0,0,0,1,1,0,10,10,10,9,\ldots,0,0$ and the second is zero.
With $\theta=\sqrt2-1$, use the half-open lift
$z=(c_v+\{\theta n\},c_v)$ at phase $v$ and register $n$,
where $c_P=0$ and $c_v=2$ elsewhere. These lifts satisfy the
closed guards and have raw mean-zero score
$(-(z_1+z_2),2z_1-z_2,2z_2-z_1)/3$. The diagonal comparisons
of §8 make each of the 19 updates tight. Exact min-plus replay
over $K$ gives terminal raw zero, terminal rewarded score
$(7/4)\mathbf1$ and, after two copies, $(7/2)\mathbf1$ at
$T=38$.

A complete segment of length at most $2p-1=3$ must use a
connector, since a guarded $P\to C$ path needs at least eight
edges even before the mark. The last connector lands outside
$P$ and is followed by a guarded edge. It loses at least $1$
in mean and leaves a constant score. On that score the next
guarded edge has column-0 deficit $\max(l_1,l_2)\ge2$, so
the segment loses at least $5/3$ in total before reward.
Each such segment uses at least two edges. Paying at most $e$
for the first mark and using the nonincreasing mean on the
suffix gives, for either start convention,

$$
 H_{38}^{\rm cap,\ D=3}(7/4)
 \le 7/4+(38/2)(7/4-5/3)=10/3<7/2\le H_{38}(7/4).
$$

The corrected cap retains the 19-edge piece, since
$k_\ast\ge93$ and $D\ge185$ in this example. $\square$

**Proposition 14.3 (Exact scalar reduction).** Under Theorem 14.2,
let $\mathcal S$ be the finite set of legal $P$-to-$P$ words of
length at most $D$ with exactly one mark, on the last edge.
For $w\in\mathcal S^+$, let $P_w$ be its rewarded min-plus
product matrix and $\lambda_{\min}(P_w)$ the minimum cycle mean
on its complete three-state graph, including self-loops. Then

$$
 V(e)=\sup_{w\in\mathcal S^+}\frac{\min F_w^e(0)}{|w|}
     =\sup_{w\in\mathcal S^+}\frac{\lambda_{\min}(P_w)}{|w|}.
$$

The duration $|w|$ counts original physical edges. The state at
a mark is described by one of two axes, an excess $x\in[0,B]$
and a center $h$, with finitely many interval branches per
segment.

**Proof.** At an original mark with guard $q$ and score $U$ as
above, the matrix of unperturbed candidates $U_i+M_f(i,j)$ is

$$
 \begin{pmatrix}
 0&0&0\\0&0&1+q_1-q_2\\0&1+q_2-q_1&0
 \end{pmatrix}.
$$

Writing $t=\min_i(A_i-U_i)$, column 0 has minimum $t+e$.
A minimizing row also gives $t+e$ in its own column, and
all candidates are at least $t+e$. Row 0, when minimizing,
gives three ties. Every post-mark score thus has the form
$(m,m+x,m)$ or $(m,m,m+x)$, with $0\le x\le B$.
The axis labels agree at $x=0$. Put $h=m+x/2$.

For a segment $s\in\mathcal S$ and elevated input coordinate
$i\in\{1,2\}$, set $a_j=\min_{l\ne i}P_s(l,j)$ and
$b_j=P_s(i,j)$. Its output coordinates are exactly
$m+\min(a_j,b_j+x)$. Partition $[0,B]$ at the breakpoints
$a_j-b_j$ in that interval. On each piece write
$\min(a_j,b_j+x)=\alpha_j+\sigma_j x$ with
$\sigma_j\in\{0,1\}$ and $\alpha_j\in K$. Coordinate 0 is
minimal at the output. Its two gaps are nonnegative affine
functions with at most one positive gap, so the output axis
is fixed on each interval interior unless the output is
scalar. By continuity retain the endpoints with the labels
identified at zero. If $k$ is the elevated coordinate
(or $k=1$ for scalar output), then

$$
 x'=\alpha_k-\alpha_0+(\sigma_k-\sigma_0)x,\qquad
 h'-h=\alpha_0+x'/2+(\sigma_0-1/2)x .
$$

For $x'=\pm x+\text{constant}$ the centered increment is
$(\alpha_0+\alpha_k)/2$. For $x'=r$ constant it is
$\alpha_0+r/2+(\sigma_0-1/2)x$. The one mark adds $e$
to every product entry, leaving the projective transition
and breakpoints independent of reward for that segment.
The duration of the transition is $|s|$.

Write $\beta=\sup_{w\in\mathcal S^+}\min F_w^e(0)/|w|$.
It is positive since $u\in\mathcal S$. After the first mark
the mean is at most $e$ and the spread at most $B$. By
monotonicity a body $w$ through the last mark has terminal
minimum at most $\min F_w^e(0)+e+B$. For any unmarked suffix
from a post-mark score its final minimum is at most the
incoming mean $m+x/3\le m+B/3$. Consequently the capped
horizon optimum is at most $\beta T+e+4B/3$, including words
with at most one mark whose payoff is at most $e$. Theorem 14.2
gives $V(e)\le\beta$. Conversely each $w$ repeats legally
at $P$ and monotonicity gives
$\min F_{w^j}^e(0)\ge j\min F_w^e(0)$. Taking the value limit
at these horizons proves $V(e)=\beta$.

The normalized minimum of a $j$-edge walk in the product graph
of $P_w$ converges to its minimum cycle mean. Indeed, subtract
that mean from every edge weight. Deleting nonnegative cycles
leaves a walk of length at most two, bounding the shifted
minimum below uniformly in $j$. Repeating a minimizing cycle
and taking a partial traversal bounds it above uniformly in
$j$. This proves
$\lim_{j\to\infty}\min F_{w^j}^e(0)/j=\lambda_{\min}(P_w)$.
The repetition lower bound and the fact that each $w^j$
belongs to $\mathcal S^+$ give the two inequalities needed
for the second supremum identity.

Equivalently, $V(e)$ is the supremum of
$\limsup_{k\to\infty}(h_k-h_0)/\sum_{i=1}^k|s_i|$ over
successive legitimate scalar transitions $s_i\in\mathcal S$
from physically reachable first-mark scores. Ending at a mark
gives physical payoff $h_k-x_k/2$, differing from the center
by at most $B/2$. With a fixed prefix, its length and initial
center have vanishing effect on the rate, so every such scalar
rate is at most $V(e)$. Conversely, choose a fixed physical
prefix reaching a first mark, for example $u$ from $P$. By
nonexpansiveness, starting any periodic body from its terminal
score instead of virtual zero changes the final payoff by at
most the norm of that score, uniformly in the number of
periods. Repetitions of $w\in\mathcal S^+$ therefore give scalar
rates at least $\min F_w^e(0)/|w|$. The first supremum identity
proves the reverse bound. $\square$

For $e\in K$ the segments, their interval endpoints and each
periodic rate are exactly computable in $K$. The orbit must
follow its actual branch intervals, with affine reset rewards
evaluated at the actual incoming excess. Translations and
reflections can have infinite orbits. The finite interval
description leaves open exact optimization, attainment of
the supremum by a period and field membership. A certified
optimal period gives a value in $K$ by the cycle mean formula.
Effective real approximation follows also from
$(H_T(e)-1)/(T+1)\le V(e)\le(H_T(e)+B)/T$, by closing a
maximizing word with a constant $-1$ connector and using
subadditivity. The gap is $O(1/T)$.

The ordinary mathematical proofs use
q61-original-linear-window.txt and
q61-original-return-one-dimensional.corrected.txt.
The independent audit
consensus-rnd/sshx/6b0b0a8ceab740914e08bea6/attempt-1/result.json
checks the linear window, the corrected cap and scalar formulas,
including exact quadratic-field replay of the counterexample.
Exact values at arbitrary reward for the original family
remain open in general. For arbitrary primitive inputs with
payoffs in $\mathbb Q(\sqrt2)$, the exact finite-time computation
of $V(G,H,P)$ and whether it always belongs to that field
remain open in Meyerovitch–Young Question 6.1.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 15. Exact two-state reduction for the original returns

Assume Theorem 14.2 with $e\in K=\mathbb Q(\sqrt2)$ and a certified
positive one-mark return. Use its cap $D$ and the family $\mathcal S$
of Proposition 14.3. Each $s\in\mathcal S$ is a legal $P$-to-$P$
word ending in its sole mark, with rewarded product $P_s$ and
physical duration $\ell_s=|s|\le D$. Since the mark is $C\to P$
with $C\ne P$, at least one edge precedes it, so $\ell_s\ge2$.
The cap leaves the first-mark prefix and the final unmarked suffix
unrestricted. We use the physical-rate identities of Proposition
14.3, with zero initial score vector and both Bob endpoints free.

**Proposition 15.1 (Compression and centered gain).** For the
original mark with guard $q\in\{2,3\}^2$, let $U^q$ be its
mean-zero guard score. The unperturbed matrix $M^q$ has guarded
candidate rows

$$
 [U_i^q+M^q(i,j)]_{i,j}
 =\begin{pmatrix}0&0&0\\0&0&\delta_{12}\\0&\delta_{21}&0\end{pmatrix},
 \qquad \delta_{ij}=1+q_i-q_j.
$$

For input $A$ put $t_i=A_i-U_i^q$. The rewarded column-0 minimum
is $m=e+\min_i t_i$. All candidates are at least $m$. A minimizing
row 0 gives three outputs equal to $m$. A minimizing row 1 gives
$A'_0=A'_1=m$ and $m\le A'_2\le m+\delta_{12}$, and a minimizing
row 2 gives $A'_0=A'_2=m$ and $m\le A'_1\le m+\delta_{21}$.
Thus every mark gives $A'_0=\min(A'_1,A'_2)$ and
$-\delta_{12}\le y'\le\delta_{21}$ for $y'=A'_1-A'_2$. The
equal guards give $[-1,1]$, while $(2,3)$ gives $[0,2]$ and
$(3,2)$ gives $[-2,0]$. Hence $X=[-2,2]$ contains every marked
output in the signed coordinate and is invariant under every
actual return. With $h=(A_1+A_2)/2$, at every marked boundary
the free-endpoint minimum satisfies $h-\min A=|y|/2\le1$.

In each row of the rewarded mark, column 0 is the minimum of
columns 1 and 2. This identity survives min-plus multiplication
on the left, since taking the minimum over preceding rows
commutes with taking the minimum over the two columns. Thus it
holds for every $P_s$. Write $\mathcal E(u,v)=(\min(u,v),u,v)$
and define the complete two-state matrix by
$Q_s(i,j)=\min\{P_s(0,j),P_s(i,j)\}$ for $i,j\in\{1,2\}$.
Substitution of $\mathcal E(u,v)$ in the original update gives
$\min\{u+Q_s(1,j),v+Q_s(2,j)\}$ in column $j=1,2$. The row
identity recovers column 0, so

$$
 F_s^e(\mathcal E(u,v))=\mathcal E((u,v)\otimes Q_s).
$$

The identity composes in play order. For $w=s_1\cdots s_n$,
put $Q_w=Q_{s_1}\otimes\cdots\otimes Q_{s_n}$ and
$\ell(w)=\sum_{j=1}^n\ell_{s_j}$. Since
$0=\mathcal E(0,0)$ and $\min\mathcal E(u,v)=\min(u,v)$, the
physical payoff $\min F_w^e(0)$ equals $\min((0,0)\otimes Q_w)$.
The same holds for every power of $w$. The minimum-cycle-mean
limit of Proposition 14.3 therefore identifies
$\lambda_{\min}(P_w)=\lambda_{\min}(Q_w)$. For entries
$a_w,b_w,c_w,d_w$ in row order, the two loops and the two-cycle give

$$
 V(e)=\sup_{w\in\mathcal S^+}
       \frac{\lambda_{\min}(Q_w)}{\ell(w)},\qquad
 \lambda_{\min}(Q_w)=\min\{a_w,d_w,(b_w+c_w)/2\}.
$$

For any complete two-state matrix $Q$ with entries $a,b,c,d$
in row order, put $\alpha=c-a$, $\beta=d-b$,
$I(Q)=[\min(\alpha,\beta),\max(\alpha,\beta)]$ and
$\tau(Q)=\min(a+d,b+c)/2$. At every real $y$ the signed update
$f_Q(y)$ and centered increment are

$$
 \begin{aligned}
 f_Q(y)&=\min(y+a,c)-\min(y+b,d)
 =\begin{cases}
 \operatorname{clip}_{I(Q)}(y)+a-d & \alpha\ge\beta,\\
 c-b-\operatorname{clip}_{I(Q)}(y) & \alpha\le\beta,
 \end{cases}\\
 h'-h&=\frac{\min(y+a,c)+\min(y+b,d)-y}{2}
       =\tau(Q)-\tfrac12\operatorname{dist}(y,I(Q)).
 \end{aligned}
$$

Here $\operatorname{clip}$ is projection onto the closed
interval. The two minima switch at $\alpha$ and $\beta$.
Between them the increment is $(a+d)/2$ when $\alpha\ge\beta$
and $(b+c)/2$ when $\alpha\le\beta$, in each case $\tau(Q)$.
Below and above the interval the slopes are $1/2$ and $-1/2$,
respectively. The formulas agree when the thresholds coincide.
Both endpoints, including a singleton interval, have zero
distance penalty. $\square$

**Theorem 15.2 (Ceiling, closed support and finite bounds).**
Write $I_s=I(Q_s)$, $\tau_s=\tau(Q_s)$ and $f_s=f_{Q_s}$.
Define the upper envelope and critical labels by

$$
 \Lambda=\max_{s\in\mathcal S}\frac{\tau_s}{\ell_s}\in K,\qquad
 \mathcal S_*=\{s\in\mathcal S:\tau_s=\Lambda\ell_s\}.
$$

With $E_0=X$ and
$E_{n+1}=\bigcup_{s\in\mathcal S_*}(X\cap I_s\cap f_s^{-1}(E_n))$,
one has $V(e)=\Lambda$ exactly when $E_n\ne\varnothing$ for
every $n$. For every integer $N\ge1$, set

$$
 U_N=\max_{w\in\mathcal S^N}
 \frac{\tau(Q_w)-\tfrac12\operatorname{dist}(X,I(Q_w))}{\ell(w)}.
$$

Then $U_N$ is computable exactly in $K$ and
$V(e)\le U_N\le\min\{\Lambda,V(e)+1/N\}$. Also
$E_N=\varnothing$ exactly when $U_N<\Lambda$.

**Proof.** The deficit in one step from $y$ is
$\Lambda\ell_s-\tau_s+\operatorname{dist}(y,I_s)/2\ge0$.
It vanishes exactly for critical $s$ with $y\in I_s$.
The recursion therefore describes the starts of $n$ consecutive
zero-deficit steps. The sets are nested by truncation. The
restriction of $f_s$ to $I_s$ is an affine isometry with
coefficients in $K$, so the recursion computes finite unions
of closed $K$-endpoint intervals, including singletons.

For each $w\in\mathcal S^N$ the normal form for the whole
product gives its maximal centered gain on $X$ as the numerator
of $U_N$. Interval distance and all the finite products and
comparisons use ordered arithmetic in $K$. The maximum is
attained. Summing the step deficits gives $U_N\le\Lambda$, with
equality exactly when some length-$N$ word has zero total
deficit from a point of $X$, equivalently $E_N\ne\varnothing$.
The complete $N$-label blocks of a physical marked body together
gain at most $U_N$ times their total physical duration. Each block
starts in $X$, and the fewer than $N$ remaining labels have
uniformly bounded gain and duration for fixed $N$. The physical
scalar-rate identity gives $V(e)\le U_N$. In particular equality
$V(e)=\Lambda$ forces nonempty support at every depth.

Conversely, if every $E_n$ survives, nested compactness gives
a common start $y_0$. Finite branching of the feasible label
words at that start gives an infinite sequence with zero
deficit at every step, by choosing at each stage an extension
having arbitrarily long continuations. From the virtual score
$\mathcal E(y_0/2,-y_0/2)$, the center gains exactly $\Lambda$
times the physical duration. Replay the same legal
labels after a fixed physical prefix ending at a mark. Every
word map is sup-norm nonexpansive by monotonicity and common-shift
equivariance. The difference between the physical and virtual
centers is therefore bounded uniformly by the initial score
distance. The free-endpoint payoff differs from the physical
center by at most $1$, and the fixed prefix has vanishing effect
on the normalized rate. This gives rate $\Lambda$ and hence
$V(e)=\Lambda\in K$. If $V(e)<\Lambda$, some depth is empty
and gives the exact strict-gap certificate $V(e)\le U_N<\Lambda$.

To bound the approximation error, choose a maximizing word $w$
and signed input $y\in X$ for $U_N$. Start virtually at
$\mathcal E(y/2,-y/2)$, whose center is zero and sup norm is
$|y|/2\le1$. The output center is $U_N\ell(w)$, and its
free-endpoint minimum is at least $U_N\ell(w)-1$. Comparing
with physical zero by nonexpansiveness yields
$m=\min F_w^e(0)\ge U_N\ell(w)-2$. By monotonicity and common-shift
equivariance, $\min F_{w^k}^e(0)\ge km$ for all $k\ge1$.
The repetitions are legal at $P$, so $V(e)\ge m/\ell(w)$.
Since $\ell(w)\ge2N$, this gives $U_N-V(e)\le1/N$. $\square$

**Proposition 15.3 (Exact repeatability of a proposed word).**
For each label let $g_s(y)=\varepsilon_s y+\kappa_s$ be the
unclipped isometry in the formula for $f_s$. Either branch
with its corresponding offset works on a singleton $I_s$.
For $w=s_1\cdots s_n$, let $G_0=\mathrm{id}$,
$G_j=g_{s_j}\circ\cdots\circ g_{s_1}$ and
$G_n(y)=\varepsilon_w y+\kappa_w$. The one-copy zero-penalty
starting set is the closed interval, possibly empty,

$$
 J_w=X\cap\bigcap_{j=1}^n G_{j-1}^{-1}(I_{s_j}).
$$

Indeed, each membership test keeps the actual signed update
equal to the corresponding unclipped one. Exact repetition
requires all period-boundary states to lie in $J_w$. If
$\varepsilon_w=1$, boundedness forces $\kappa_w=0$ and any
point of nonempty $J_w$ then works. If $\varepsilon_w=-1$,
a start $y$ works exactly when $y$ and $\kappa_w-y$ both lie
in $J_w$. Such a pair exists exactly when $\kappa_w/2\in J_w$,
by convexity and the fixed point at that midpoint. These tests
use exact arithmetic in $K$.

A successful test gives a fixed point in $J_w$. Its virtual
gain per copy is
$\sum_{j=1}^n\tau_{s_j}$. Bounded comparison with physical zero
and the cycle-mean limit identify this gain with
$\lambda_{\min}(P_w)=\lambda_{\min}(Q_w)$. Thus critical labels
and a successful test certify the exact periodic rate
$\lambda_{\min}(P_w)/\ell(w)=\Lambda$. Conversely, if the
physical period has rate $\Lambda$, its continuous signed
return map sends $X$ into itself and has a fixed point by the
intermediate value theorem. At that point the gain per copy
equals $\lambda_{\min}(P_w)$ by the same comparison and limit.
Its total deficit is zero, so all labels are critical and the
fixed point passes the zero-penalty test. $\square$

GPT Pro supplied the ordinary proof of the compression, normal
form, support criterion and repeatability test. An independent
audit verified the argument and established the $1/N$ bound
using the original physical durations. The argument leaves
open finite-time recognition of equality, the existence of a
periodic optimizer in every attaining instance, and exact evaluation
and field membership when $V(e)<\Lambda$.

## 追加锚（本行以下为增补区）

## 16. Exact values above the uncut rate for the original returns

Assume Theorem 14.2 with $e\in K=\mathbb Q(\sqrt2)$ and a certified
positive one-mark return $u$ of duration $p$ and gain at least $g>0$.
Keep the original three-state matrices and the capped family
$\mathcal S$ of Proposition 14.3. Each label $s$ is an actual
$P$-to-$P$ word ending at its sole mark, of physical duration
$2\le\ell_s\le D$. For $w=s_1\cdots s_n$, put
$\ell(w)=\sum_{j=1}^n\ell_{s_j}$ and $Q_w=Q_{s_1}\otimes\cdots\otimes Q_{s_n}$
using Proposition 15.1. Alice chooses the whole word before Bob
minimizes, with both Bob endpoints free. The exact physical payoff is

$$
 W_e(w)=\min F_w^e(0)=\min((0,0)\otimes Q_w).
$$

Write the signed state as $y\in X=[-2,2]$ and the center as $h$.
With $I_s=[l_s,b_s]$ and the coefficients from §15, a step has
update and centered gain

$$
 f_s(y)=\varepsilon_s\operatorname{clip}_{I_s}(y)+\kappa_s,
 \qquad r_s(y)=\tau_s-\tfrac12\operatorname{dist}(y,I_s).
$$

Let $f_w$ be the composed signed map and $R_w(y)$ the sum of
these gains from $y$. A marked start of center $h$ and signed
state $y$ has exact terminal free-endpoint payoff
$h+R_w(y)-|f_w(y)|/2$. A step is uncut when its incoming state is
in the closed interval $I_s$, including either endpoint or a
singleton. It clips strictly when the incoming state is $y<l_s$
or $y>b_s$.

**Theorem 16.1 (Strict reset domination).** Suppose some $N\ge1$
and $a\in K$ satisfy $R_w(y)\le a\ell(w)$ for every uncut
$N$-label trajectory from $y\in X$. Suppose a legal physical
period has exact rate $L\in K$ with $L>a$. A finite search computes
$V(e)\in K$ exactly and returns an attaining period of original
return words. The search uses simple reset cycles of bounded
total physical duration.

**Proof.** For every $w=s_1\cdots s_N$, compute the closed
starting interval $J_w$ of Proposition 15.3 by pulling back each
$I_{s_j}$ under the preceding unclipped isometries and intersecting
with $X$. The certificate checks $\sum_j\tau_{s_j}\le a\ell(w)$
for each nonempty $J_w$. Empty intervals impose no constraint.
All tests use ordered arithmetic in $K$. Set

$$
 M=\max\bigl(0,\max_{s\in\mathcal S}(\tau_s-a\ell_s)\bigr),
 \qquad C_0=(N-1)M,\qquad C=NM.
$$

Split any uncut trajectory into blocks of $N$ labels and a tail
of fewer than $N$ labels. Each block starts in $X$ and satisfies the
certificate, so the gain in physical time $t$ is at most $at+C_0$.
An uncut prefix followed by one strictly clipped step has gain
strictly less than $at+C$, since the last gain is strictly below
$\tau_s$.

A witness period with marks can be rotated to a marked boundary
at $P$. Theorem 14.2 replaces longer inter-mark pieces by legal
capped words of the same physical duration with coordinatewise
dominating outputs, also under repetition. A witness without marks
has rate at most zero, so the positive capped return $u$ supplies
a rate at least as large. Thus a capped period $w$ has rate at
least $L$. For $Q_w$ with entries $a_w,b_w,c_w,d_w$ in row order,
its exact physical rate is

$$
 \frac{\lambda_{\min}(P_w)}{\ell(w)}
 =\frac{\lambda_{\min}(Q_w)}{\ell(w)}
 =\frac{\min\{a_w,d_w,(b_w+c_w)/2\}}{\ell(w)} .
$$

The alternating Bob cycle uses two traversals, of total physical
duration $2\ell(w)$. The continuous map $f_w:X\to X$ fixes some
$y_*$, computable on its affine pieces over $K$. From
$\mathcal E(y_*/2,-y_*/2)$, each period translates the entire score
by $R_w(y_*)$. Nonexpansiveness bounds the difference from the
physical trajectory by the initial score distance over every
common word. This gives rate $R_w(y_*)/\ell(w)$ from physical zero
or after a fixed prefix to $P$, and justifies rotation at a marked
boundary. A partial final copy has bounded duration and payoff
change, so the rate holds at every horizon. The fixed-point
trajectory must clip strictly at least once, since otherwise
its repeated gain would obey the bound $at+C_0$ for arbitrarily
large $t$ despite its rate being at least $L>a$.

The finite reset set is

$$
 Y=\{\varepsilon_s l_s+\kappa_s:s\in\mathcal S,\ -2<l_s\}
   \,\cup\,
   \{\varepsilon_s b_s+\kappa_s:s\in\mathcal S,\ b_s<2\}
   \ \subseteq X .
$$

The inequalities select the sides with strictly clipped inputs in
$X$, so $|Y|\le 2|\mathcal S|$. For $p_0,q_0\in Y$, a reset edge
is an actual nonempty word $v$ from $p_0$ whose steps are uncut
through the penultimate label and whose final input satisfies the
strict clipping test with output $q_0$. Record the word, its exact
gain $R_v(p_0)$, and its full
duration $\ell(v)$. A single label may form an edge, and parallel
edges retain their individual durations. Check all guards on the
trajectory from $p_0$.

Cut the fixed-point witness period immediately after a strict clip,
then at its subsequent strict clips. This gives a closed walk on
$Y$. Each splice preserves the Alice phase $P$ and the signed
state, so gains and durations add. Deleting subwalks between
repeated vertices decomposes a closed walk into simple cycles,
including loops. Its rate is a duration-weighted average of their
rates. At least one such cycle has rate at least $L$.

Write $m=|Y|$. A simple cycle has at most $m$ reset edges, so
its gain in total physical duration $t$ is less than $at+mC$.
Every simple cycle of rate at least $L$ therefore satisfies

$$
 t<\frac{mC}{L-a},\qquad
 t\le T_*=\left\lfloor\frac{mC}{L-a}\right\rfloor .
$$

The witness ensures $m>0$ and $T_*\ge1$. Compute the floor by
exact integer comparisons in $K$. Enumerate words from
each state of $Y$ up to physical duration $T_*$, stopping at the
first strict clip, and record the resulting reset edges. Take
$\rho$ to be the maximum exact gain divided by total duration over
simple cycles of total duration at most $T_*$. Keep a realizing
word for every edge of the maximizing cycle. The search is finite
because all label durations are positive integers. It includes
a cycle of rate at least $L$, and every longer simple cycle has
rate below $L$. All closed walks thus have rate at most $\rho$.

A finite marked body with a strict clip splits into the prefix
through its first clip, the reset walk through its last clip, and
the uncut suffix. Delete cycles from the reset walk, leaving at
most $m-1$ edges. The deleted cycles contribute at most $\rho$
times their durations. The remaining edges and first-clip prefix
each contribute at most $a$ times their duration plus $C$, and
the suffix contributes at most $a$ times its duration plus $C_0$.
Since $\rho>a$, the total centered gain is at most
$\rho t+mC+C_0$. The uncut bound gives the same estimate for a
body with no clip.

Repetitions of the positive cap return have physical payoff at
least $kg$ at duration $kp$, so the body bound gives
$\rho\ge g/p>0$. For an original horizon $T$, Theorem 14.2 gives
all-horizon equality with capped bodies. The score through the
first mark is coordinatewise at most $e+B$, with $B$ the spread
bound of §14. The minimum after an unmarked suffix is at most
the last marked minimum plus $B/3$, since the marked minimum
occurs at least twice and the suffix cannot increase the mean.
With body duration $t$, this bounds the full payoff by
$\rho t+mC+C_0+e+4B/3\le\rho T+mC+C_0+e+4B/3$.
A word with at most one mark has payoff at most $e$. Conversely,
the concatenated maximizing cycle returns exactly to its initial
signed state, so the same virtual-to-physical comparison gives
an original periodic word of rate $\rho$. Thus the exact value is

$$
 V(e)=\rho=\max_{\gamma}
 \frac{\sum_{(p_0,v,q_0)\in\gamma} R_v(p_0)}
      {\sum_{(p_0,v,q_0)\in\gamma}\ell(v)}\ \in K ,
$$

where $\gamma$ ranges over the enumerated simple cycles of total
physical duration at most $T_*$.
$\square$

The constant $-1$ connector $P\to C$ followed by the $(2,2)$ mark
has duration $2$, payoff $e-5/3$ from physical zero (§12), and
periodic rate $(e-5/3)/2$. Its compressed matrix is constant, with
guard $\{0\}$ and output $0$. At $e=7/4$, the step is uncut from
$y=0$ with centered gain $1/12$ and strictly clipped from $y=1$
with centered gain $-5/12$. The repeated physical trajectory
from zero is uncut, so this return can certify the cap but cannot
supply the strict witness.

**Strict branch and open boundary.** Let $U_n^{\rm nc}$ be the
maximum of $\sum_j\tau_{s_j}/\ell(w)$ over uncut $n$-label
trajectories from $X$, with value $-\infty$ at infeasible depths,
and put $v_{\rm nc}=\inf_{n\ge1}U_n^{\rm nc}$. The interval test
computes each $U_n^{\rm nc}$. Infeasibility persists at later
depths. Otherwise the uncut block bound with $a=U_N^{\rm nc}$, and
$\ell(w)\ge 2n$, gives $\limsup_n U_n^{\rm nc}\le U_N^{\rm nc}$
for each $N$, so $U_n^{\rm nc}\to v_{\rm nc}$. Replaying a virtual
uncut trajectory from physical zero lowers its payoff relative
to the virtual centered gain by at most $2$, using the initial
score distance and the terminal endpoint correction. The scalar
identity of Proposition 14.3 then gives $v_{\rm nc}\le V(e)$.

A certificate implies $v_{\rm nc}\le a<L\le V(e)$. Conversely,
if $V(e)>v_{\rm nc}$, some feasible depth gives
$a=U_N^{\rm nc}<V(e)$, or an infeasible depth supplies $a=0$.
The periodic supremum of §15 gives a capped witness above $a$.
Dovetailing the depth tests and capped period enumeration therefore
terminates exactly on the strict branch. Theorem 15.2 supplies
the exact value at $V(e)=\Lambda=\max_s\tau_s/\ell_s$. The case
$V(e)=v_{\rm nc}<\Lambda$ remains open in general for the original
capped compiler, as does unrestricted Meyerovitch–Young Question 6.1.

The original-return proof is from q61-original-reset-dominated.txt,
with independent audit 6b0b1382f38dccc3b606385e, attempt 1.
The clipped-reset cycle deletion and duration cutoff come from the
repository's earlier common-switching-cost analysis,
q61-two-mode-reset-cycle-exact.txt, §§2–4.

## 追加锚（本行以下为增补区）

## 17. Literal complementary returns and the exact inc-halt value

Use the unscaled compiler of §8 for the program whose only instruction $q_0$
increments counter 1 and jumps to Halt $H$. Its transfer parameters are
$(b,a,r,s)=(1,10,1,10)$. Reward each of the four original $C\to P$ marks
by adding $e$ to every entry. The constant $-1$ connectors remain unmarked,
as in §14. Write $\rho=\sqrt2$ and let $K=\mathbb Q(\rho)$.
The payoff and physical duration are those of §2 and of Meyerovitch–Young,
equation (6). [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)

**Theorem 17.1 (Nonperiodic optima for two literal return families).**
The equal-duration pair $E_+,E_-$ specified below has restricted value

$$
 V_E(e)=\frac{e+(-18+10\rho)/3}{9}.
$$

For the unequal-duration pair $U_+,U_-$, the restricted value is

$$
 V_U(e)=\frac{(3-2\rho)e-19+40\rho/3}{13-8\rho}
 \qquad
 \left(\frac{-5+7\rho}{3}\le e\le\frac{34-17\rho}{3}\right).
$$

The value in each case is optimized over arbitrary concatenations of its two
words, from zero Bob scores. An uncut irrational rotation attains the value.
Every eventually periodic concatenation has strictly smaller rate for the
equal-duration pair at every $e$, and for the unequal-duration pair in the
interior of its displayed interval.

**Proof.** The tag lists $T$ and $T'$ specify the following guarded operations.
In $T$ take the rows in order, omitting the transfer loop. In $T'$ take all
the rows. The tests require the indicated source circle coordinates to be
zero modulo one. The return has literal target $(0,0)$ at $P$.

| Tag | Phases | Integer displacement | Tested coordinates |
| --- | --- | --- | --- |
| prelude | $P\to X$ | $(0,0)$ | none |
| after-x | $X\to Y$ | $(0,0)$ | $1$ |
| seed | $Y\to S$ | $(1,0)$ | $1,2$ |
| start-machine | $S\to q_0$ | $(0,0)$ | $2$ |
| inc-entry | $q_0\to L$ | $(-1,0)$ | $2$ |
| inc-first-exit | $L\to R$ | $(10,0)$ | $1$ |
| inc-transfer | $R\to R$ | $(1,-1)$ | none |
| inc-second-exit | $R\to H$ | $(0,0)$ | $2$ |
| halt | $H\to C$ | $(0,0)$ | $2$ |
| return | $C\to P$ | $(0,0)$ | $1,2$ |

Here the inc tags denote the corresponding operations of the $q_0$ transfer.
The following branch indices are zero based. For a displacement $d$ on an
edge $v\to v'$ set $c_P=0$ and $c_v=2$ for every other phase. For each axis
$i=1,2$, take source intervals $[0,0],[1,1]$ in that order if tested,
and $[0,1]$ otherwise. For each such interval $[p,q]$, visit wraps
$k=-|d_i|-1,\ldots,|d_i|+1$ in increasing order. With
$\sigma=(\rho-1)d_i-k$, keep each interval

$$
 [\max(p,-\sigma),\,\min(q,t_{\max}-\sigma)]
$$

whose lower endpoint is at most its upper endpoint. Here $t_{\max}=0$
for the return and $1$ otherwise. Add $c_v$ to its endpoints to obtain
$l_i,u_i$, and put $\eta_i=c_{v'}-c_v+\sigma$. Number the Cartesian
product of the two retained lists with axis 2 varying fastest.
Each index specifies a legal Alice edge. Its guard describes when the
diagonal candidates attain the Bob minima.

| Word | List | Branch indices |
| --- | --- | --- |
| $B_+$ | $T$ | $(4,5,5,11,7,5,5,5,2)$ |
| $B_-$ | $T$ | $(4,5,5,11,7,4,11,11,2)$ |
| $E_+$ | $T$ | $(1,11,5,11,7,5,5,5,2)$ |
| $E_-$ | $T$ | $(4,5,5,11,0,5,11,5,2)$ |
| $U_+$ | $T$ | $(4,1,6,11,7,5,5,5,2)$ |
| $U_-$ | $T'$ | $(4,5,5,11,0,5,1,5,5,2)$ |

The unrewarded matrix of a branch in units of $1/3$ is the array
$\widehat M=3M$ of §8. Its entries are given by

$$
 \widehat M_{ij}=3\eta_j-\eta_1-\eta_2+3C_{ij},
 \qquad
 \eta_0=0,\qquad
 C=\begin{pmatrix}
 0&u_1&u_2\\
 -l_1&0&1\\
 -l_2&1&0
 \end{pmatrix}.
$$

To reproduce the products, initialize $P_w$ to the first $\widehat M$ of
the word and update its entries for each subsequent $\widehat M$ by
$(P_w)_{ij}\leftarrow\min_{0\le k\le 2}((P_w)_{ik}+\widehat M_{kj})$,
using the old array throughout each update. Include the last mark before
taking the minima for compression. In each row of a mark, column 0
equals the minimum of columns 1 and 2, and the product preserves this
identity. Consequently $\mathcal E(u,v)=(\min(u,v),u,v)$ is the exact
score representation at the return boundaries, with terminal payoff
$\min(u,v)$. Substitution of $\mathcal E(u,v)$ in the three-state update
gives the rewarded two-state matrix $Q_w$ by

$$
 3(Q_w(i,j)-e)=\min\bigl((P_w)_{0j},(P_w)_{ij}\bigr),
 \qquad i,j\in\{1,2\}.
$$

The recurrence gives the following arrays $3(Q_w-eJ)$, where $J$ is the
two-by-two all-ones matrix. All the branch bounds, additions and minima
in this replay are exact in $K$.

$$
\begin{aligned}
 B_+,E_+&:\quad
 \begin{pmatrix}-32+20\rho&13-10\rho\\10-10\rho&10-10\rho\end{pmatrix},
 & B_-&:\quad
 \begin{pmatrix}-35+20\rho&-32+20\rho\\-35+20\rho&10-10\rho\end{pmatrix},\\
 E_-&:\quad
 \begin{pmatrix}-33+20\rho&-30+20\rho\\-33+20\rho&12-10\rho\end{pmatrix},
 & U_+&:\quad
 \begin{pmatrix}-31+20\rho&14-10\rho\\-28+17\rho&11-10\rho\end{pmatrix},\\
 U_-&:\quad
 \begin{pmatrix}-35+23\rho&13-10\rho\\-35+23\rho&16-13\rho\end{pmatrix}.
\end{aligned}
$$

For entries $A,B,C,D$ of the rewarded $Q_w$ in row order, put
$y=u-v$, $m=(u+v)/2$, $l=D-B$, $g=C-A$, $d=A-D$ and $\tau=(A+D)/2$.
In every displayed matrix $l<g$. The column minima are
$u+A-\max(0,y-g)$ and $v+D-\max(0,l-y)$, so

$$
 y'=\operatorname{clip}_{[l,g]}(y)+d,\qquad
 m'-m=\tau-\tfrac12\operatorname{dist}(y,[l,g]).
$$

For the pairs here the plus upper guard endpoint and minus lower guard
endpoint coincide at $c$. On a strip $I=[L,U]$ the guards intersect $I$
in $[L,c]$ and $[c,U]$, respectively. The translations are $a=U-c>0$
and $-b=L-c<0$. In $x=y-L$ with width $W=a+b$, each signed map on the
whole strip is $x'=\operatorname{clip}_{[0,W]}(x+d)$. The overshoot is
$s=x+d-x'$ and the centered gain is $r=\tau-|s|/2$. For physical
durations $\ell_+,\ell_-$, the full-guard slope calibration gives

$$
 D_*=b\ell_++a\ell_-,\qquad
 v_*=\frac{b\tau_++a\tau_-}{D_*},\qquad
 h=\frac{\ell_-\tau_+-\ell_+\tau_-}{D_*}.
$$

Both labels satisfy $\tau-v_*\ell=hd$. Thus on every step, including
the clipped portions of the strip,

$$
 r-v_*\ell-h(x'-x)=hs-\tfrac12|s|.
$$

When $|h|\le 1/2$, summing bounds the centered gain by $v_*$ times
the total physical duration plus a bounded endpoint term. Starting
at $x_0=0$, choose plus when $x<b$ and minus otherwise. The orbit
$x_n=na-W\lfloor na/W\rfloor$ stays in the strip and has zero
overshoot at every step, so the same identity gives limiting rate $v_*$.

Min-plus monotonicity and equivariance under a common score shift
bound the distance between physical zero and any fixed virtual
start propagated through the same word by their initial sup-norm
distance. The virtual terminal minimum is $m'-|y'|/2$, with bounded
$|y'|$ on $I$. Thus the upper bound and rotation rate transfer to
physical scores. Partial returns change duration and payoff by
bounded amounts because these words and their edge costs are finite.
The same value is the supremum of finite zero-start payoff rates.
If a finite concatenation had higher rate, repeating it would give
at least that rate by monotonicity and common translations.

When $|h|<1/2$, any strict overshoot makes the one-step inequality
strict. The signed map of a period is continuous from $I$ into $I$
and has a fixed point there. At that point an uncut period would
require $an_+=bn_-$ for nonnegative integer counts with
$n_++n_->0$. This is impossible for irrational $a/W$. Hence
the gain on a fixed-point period is strictly below $v_*$ times its
duration. Its repeats have that same smaller rate from physical
scores by the uniform comparison, also after any fixed prefix.

For the $E$ pair, put $\delta=10\rho-14$. The two guards are
$[-1,-\delta]$ and $[-\delta,0]$, with $I=[-1,0]$,
$c=-\delta$, $a=\delta$ and $b=1-\delta$. Both durations are $9$,
and $a/W=\delta$ is irrational. The gains are
$\tau_+=e+(-22+10\rho)/6$ and $\tau_-=e+(-21+10\rho)/6$,
so $h=-1/6$ and the calibration gives $V_E(e)$.

For the $U$ pair the guards are $[-1,1-\rho]$ and $[1-\rho,0]$.
Take $c=1-\rho$, $a=10\rho-14$, $b=17-12\rho$ and

$$
 I=[-16+11\rho,-13+9\rho]=[c-b,c+a],\qquad
 W=3-2\rho,\qquad a/W=2\rho-2.
$$

The endpoints satisfy $-1<L<c<U<0$. The durations are $9$ and $10$,
and the gains are $e+(-20+10\rho)/6$ and $e+(-19+10\rho)/6$.
Thus $D_*=13-8\rho$ and $h=(e+(-29+10\rho)/6)/(13-8\rho)$.
Solving $|h|\le 1/2$ gives the stated closed interval, with strict
inequality in its interior. In particular
$h(2)=-(61+6\rho)/246$ and $V_U(2)=(52\rho-59)/123$.

The $B$ pair has the same guards, translations and durations as the
$E$ pair, with $\tau_-=e+(-25+10\rho)/6$. This yields $h=1/2$ and
$v_*=(e+(10-10\rho)/3)/9$. Here repetition of $B_+$ from $y=0$
clips by $\delta$ every time and gains $\tau_+-\delta/2=9v_*$
per return. The pure period ties the rotation at this boundary
slope. $\square$

**Theorem 17.2 (Value of the original inc-halt game).**
Allow every legal Alice word of the original three-state marked game,
with either free Alice endpoints or Alice starting at $P$. Then

$$
 V(e)=\frac{e-5/3}{2}\qquad(e\ge 15/7).
$$

**Proof.** Write $\mu(A)=(A_0+A_1+A_2)/3$ for the raw three-state mean.
On each unperturbed guarded edge the three diagonal candidates sum
to the incoming score sum, since the diagonal shifts sum to zero.
Therefore that edge cannot increase the mean. A connector outputs
$(\min_i A_i-1)\mathbf 1$ and loses at least $1$ in mean.

Set $\lambda=(e-5/3)/2$. A piece from just after one mark through the
next mark starts at $P$ and earns exactly one reward $e$. If the piece
has no connector, or its last connector lands at $P$, there is a
guarded path from $P$ through the final mark. Every such path must
traverse the nine transitions of $T$ in order. The other guarded
edges are loops at their phases, so the piece has length $\ell\ge 9$.
Its mean gain is at most $e\le 9\lambda\le \ell\lambda$.

If the last connector lands outside $P$, the following edge is
guarded with source square $[2,3]^2$. Its incoming score is scalar.
In column 0, row $i$ for $i=1,2$ lowers the diagonal candidate by
$l_i$, so the column-0 deficit is at least $\max(l_1,l_2)\ge2$.
The other column deficits are nonnegative. Thus the edge loses at
least $2/3$ in unperturbed mean, even when the edge is the final mark.
Together with the connector this gives mean gain at most
$e-5/3=2\lambda\le\ell\lambda$, since the piece uses at least two edges.

The prefix through the first mark gains at most $e$ in mean, and
any final unmarked suffix gains at most zero. A word with no mark
also gains at most zero. Starting from zero scores, the free terminal
minimum is at most the mean, so every length-$N$ payoff is bounded
above by $e+\lambda N$.

For the reverse bound take the constant $-1$ connector $P\to C$
followed by the $(2,2)$ mark (branch 0 of return). Its unrewarded
matrix and column minima are

$$
 \frac13\begin{pmatrix}4&4&4\\-2&-2&1\\-2&1&-2\end{pmatrix},
 \qquad (-2/3,-2/3,-2/3).
$$

From any scalar score the two-edge word adds $e-5/3$ to every
coordinate. Repetition attains rate $\lambda$ from zero, with a
single connector loop giving bounded padding at odd horizons.
In particular $V(15/7)=5/21$. At $e=2$ the same shortcut gives the
full game a lower bound of $1/6$, above the restricted optima of
all three displayed pairs. $\square$

The branch data and last-connector calculation come from
q61-literal-rotation-exact-proof.txt, using the slope calibration of
q61-full-guard-pair-proof.txt. The original compiler and compression
are in §8 and Proposition 15.1. The literal computations in this
section have ordinary proofs and exact replay over $K$. Lean
verification of the separate general rotation criterion passed in a
scoped research build.
General Meyerovitch–Young Question 6.1 remains open.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）
## 18. Exact inc-halt value for every reward

**Theorem 18.1 (Full value of the literal inc-halt game).** Use the original
unscaled primitive graph pair of §17, with $q_0$ incrementing counter 1 and
jumping to $H$, all constant $-1$ connectors, and reward $e$ added to every
entry on each of the four literal marks. With $\rho=\sqrt2$ and
$d=(10\rho-14)/3$, the offline value is

$$
 V(e)=
 \begin{cases}
  0 & e\le0,\\
  \max\{e/19,\ (e-d)/9,\ (e-5/3)/2\} & e\ge0.
 \end{cases}
$$

This holds with free Alice endpoints and also with any prescribed Alice
start phase. As the reward increases, physical periods of lengths $19$,
$9$, and $2$ attain the three successive lines. The adjacent periods tie
at $e_0=19d/10$ and $e_1=(15-2d)/7=(73-20\rho)/21$, respectively.
Since $e_1<15/7$, this strengthens Theorem 17.2 and gives the same value
throughout its range.

**Proof.** The unrewarded guarded updates cannot increase the raw mean
$b(A)=\sum_j A_j/3$ because the three diagonal shifts sum to zero. A
connector loses at least $1$ in mean and outputs a scalar triple.
For a literal mark with singleton guard $(p,q)\in\{2,3\}^2$, put
$(a_0,a_1,a_2)=(p+q,q-2p,p-2q)$. Its three rows in units of $1/3$ are

$$
 (a_0,a_0,a_0),\qquad (a_1,a_1,a_2+3),\qquad (a_2,a_1+3,a_2).
$$

In each row column 0 is the minimum of columns 1 and 2, whose difference
has absolute value at most $6$ in these units. Taking column minima and
adding the common reward therefore leaves the score at $P$ of the form
$\mathcal E(u,v)=(\min(u,v),u,v)$ with $|u-v|\le2$.

A connector-free inter-mark piece goes from $P$ through the nine
transitions of $T$ in §17, with any compiler loops inserted. Minimize its
unrewarded mean loss over the words of length $n$ and all such
$\mathcal E(u,v)$. The exact minima are

| Physical length $n$ | Minimum loss $\ell_n$ | Maximum scaled gain $-9\ell_n$ |
| --- | --- | --- |
| $9,10,11$ | $d$ | $42-30\rho$ |
| $12,13$ | $d\rho/2$ | $-30+21\rho$ |
| $14,15,16,17$ | $d/2$ | $21-15\rho$ |
| $18$ | $(46\rho-65)/3$ | $195-138\rho$ |

To reproduce the table, use the branch enumeration and matrices
$\widehat M=3M$ of §§8 and 17, including all guarded loops. Every branch is
a legal Alice edge at its source phase. Its guard specifies tightness of
the Bob update. Propagate the two inputs $(-6,-6,0)$ and $(0,6,0)$ by
$X'_j=\min_i(X_i+\widehat M_{ij})$. These are the endpoints of
$(\min(Y,0),Y,0)$ for $Y=3(u-v)\in[-6,6]$, after removing the common
translation. If $L_j,U_j$ are the propagated endpoint scores, the output
at every intermediate $Y$ is

$$
 f_j(Y)=\min(Y+L_j+6,U_j).
$$

Indeed the scaled min-plus product of any nonempty prefix makes
$f_j(Y)=\min(Y+\alpha_j,\beta_j)$, with $\alpha_j$ the minimum of
product entries in rows 0 and 1 of column $j$ and $\beta_j$ the minimum in
rows 0 and 2. Substituting $Y=\pm6$ recovers the displayed formula since
$Y+\beta_j+6\ge\beta_j$ and $\alpha_j+6\ge Y+\alpha_j$. The empty
prefix also satisfies the formula. Evaluate
$G(Y)=\sum_j f_j(Y)-Y-\min(Y,0)$ at $-6,0,6$ and the three points
$U_j-L_j-6$ to maximize nine times the unscaled mean gain. These are
the breakpoints and endpoints since $0\le U_j-L_j\le12$.

Start with the initial pair at $P$ and extend along every outgoing
guarded branch. Keep pairs by elapsed length and Alice phase, placing
final marks in terminal buckets. Deduplicate and retain the entrywise Pareto
maxima of the six endpoint scores in each nonterminal bucket.
Reconstruction preserves their pointwise order in $Y$, and min-plus
monotonicity preserves it through every legal suffix, so this pruning
preserves terminal maxima. For a prefix whose earliest completion is
at length $m$ (elapsed length plus the remaining transitions of $T$),
discard it if $m>18$ or if $\max G<-9\ell_m$. The table targets
$-9\ell_n$ are nondecreasing with $n$. Raw-mean nonincrease along every
unrewarded edge gives $G_{\rm final}(Y)\le G_{\rm prefix}(Y)$ at the same
input. Hence every eligible completion of a prefix discarded by the
gain cutoff falls strictly below its length-$n$ target. The replay
compares differences $a+b\rho$ by sign, comparing $a^2$ with $2b^2$
when the terms have opposite signs. It finds the largest retained
$G$ at each terminal length equal to its target and checks a legal
word and input attaining it. It also checks $\ell_n>0$ and
$\ell_n\ge(19-n)d/10$, with equality in the latter at $n=9,14$.

For physical witnesses, use the zero-based branch indices of §17. The
word on $T$ with indices $(4,4,1,5,5,1,5,5,0)$ maps zero to
$-d\mathbf 1$ before reward. Insert the cleanup loops with indices
$(1,5,1,5,5,1,5,1,5,5)$ before its mark to obtain the 19-edge word
mapping zero to zero. Inserting only the first five gives a 14-edge word
mapping zero to $-(d/2)\mathbf 1$, whose line also ties at $e_0$.
The table and the connector loss give $19$ as the shortest zero-loss
marked return from physical zero at $P$ with a single final mark.
The connector $P\to C$ followed by return branch 0 gives the two-edge
word with unrewarded output $-(5/3)\mathbf 1$ as in Theorem 17.2.
All of these words act by translation on scalar input scores. Repetition
with a bounded final partial copy attains the respective rates, and a
single connector to $P$ accommodates any other prescribed start.

For $e\ge0$, let $\lambda$ be the displayed maximum. A guarded piece of
length $n\ge19$ gains at most $e\le n\lambda$. For $9\le n\le18$ the rate
is at most $(e-\ell_n)/n$. At $e_0$ the loss inequality puts it below or
on the common 9- and 19-edge lines. Its slope $1/n$ is between $1/19$
and $1/9$, so those two lines bound it on either side of $e_0$.
If a piece's last connector lands at $P$, it takes at least nine more
edges and gains at most $e-1\le e-d\le 9\lambda$. If the last connector
lands elsewhere, the next guarded edge loses at least $2/3$ in mean on
its scalar input by the column-0 deficit in Theorem 17.2. The piece then
uses at least two edges and gains at most $e-5/3\le2\lambda$.
The two-edge line is negative at $e_0<5/3$ and crosses the 9-edge line
at $e_1$, after which its larger slope makes it optimal.

The prefix through the first mark gains at most $e$ and the unmarked
suffix cannot increase mean. Thus the terminal minimum is at most
$e+N\lambda$ over $N$ edges, including for a word without marks.
For $e\le0$ the mean cannot increase anywhere. The tight advance-x
loops at $P$ from zero keep mean zero and their terminal minimum at
least $-2/3$ at every horizon. The same bounded-payoff argument applies
after a starting connector to $P$. Dividing by the horizon proves the
claimed value. $\square$

This is an ordinary proof with exact arithmetic replay over $K$.
The replay in `q61-inc-halt-small-reward-proof.txt` uses the compiler in
`q61-two-coordinate-decision.txt` and evaluates 168,498 extensions in
the table calculation. The Lean verification reported in §17 concerns
the separate general rotation criterion. General Meyerovitch–Young
Question 6.1 remains open.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 19. Exact values for two-state returns conjugate to an irrational rotation

Use the offline game of §2 with one Alice vertex and two Bob vertices.
Each label $s$ in the finite family $\mathcal S$ has a complete
$2\times2$ cost matrix $Q_s$ over $K=\mathbb Q(\sqrt2)$.
Alice chooses the entire word before Bob minimizes
over paths with both endpoints free. For a word $w=s_1\cdots s_n$, set

$$
 Q_w=Q_{s_1}\otimes\cdots\otimes Q_{s_n},\qquad
 W(w)=\min_j\bigl((0,0)\otimes Q_w\bigr)_j,\qquad
 \ell(w)=\sum_{j=1}^n\ell_{s_j}.
$$

The literal loops have $\ell_s=1$. We also allow a finite family of
composable physical returns to one Alice vertex, of positive integer
durations $\ell_s$, for which the two-state product gives the true
zero-start free-endpoint payoff $W(w)$ of every concatenation. For such
a family, $V$ is the supremum of its physical period rates. When the
original game already has the period-rate reduction of §§14–15, this
supremum is the value of that game.

Write $y=A_0-A_1$ for the signed score and $h=(A_0+A_1)/2$ for the center,
as in §16. For $Q_s$ with entries $A,B,C,D'$ in row order, the two
column minima relative to the incoming score $A_1$ are
$\min(y+A,C)$ and $\min(y+B,D')$. Their switch points $C-A,D'-B$
are the endpoints $l_s\le b_s$ of the guard $I_s$. On the guard their
difference has the form $\varepsilon_s y+\kappa_s$, with
$(\varepsilon_s,\kappa_s)=(1,A-D')$ when $C-A\ge D'-B$ and
$(-1,C-B)$ when $C-A<D'-B$. Both formulas give the same clipped
map for a singleton guard. Taking the difference and the mean as in
Proposition 15.1 gives, with $p_s(y)=\operatorname{clip}_{I_s}(y)$,

$$
 f_s(y)=\varepsilon_s p_s(y)+\kappa_s,\qquad
 r_s(y)=\tau_s-\tfrac12|y-p_s(y)|,\qquad
 \tau_s=\tfrac12\min\{A+D',B+C\},\qquad h'=h+r_s(y).
$$

The label is uncut for $y\in I_s$, including the endpoints. Suppose every
$f_s$ preserves $X=[0,W]$, where $W\in K$ is positive. Let $E\subset X$
be a finite set over $K$ containing $0,W$ and every guard endpoint in
$X$. On each open component $C_i$ of $X\setminus E$ exactly one label
$s_i$ is uncut. Write $T=f_{s_i}$ on $C_i$, and let $w_i=|C_i|$.

Suppose we are given a bijection $J$ from $X\setminus E$ to
$(\mathbb R/W\mathbb Z)\setminus F$ for a finite set $F$, carrying each
$C_i$ onto an open arc by a lift $J_i(y)=\eta_i y+\gamma_i$, with
$\eta_i\in\{1,-1\}$ and $\gamma_i\in K$. For $a\in K$ with
$a/W\notin\mathbb Q$, assume

$$
 J(Ty)=J(y)+a\bmod W
 \qquad(y\in X\setminus E,\ Ty\in X\setminus E).
$$

These hypotheses on the guards, charts and conjugacy can be checked
with ordered arithmetic in $K$. The arc endpoints come from the
one-sided chart values at $E$. Test the conjugacy on each open interval
obtained by cutting $C_i$ at the preimages of $E$ under $f_{s_i}$. In
the chosen lifts the slopes must agree and the constant difference
must be an integer multiple of $W$. Irrationality means the
$\sqrt2$ coefficient of $a/W$ is nonzero.

**Theorem 19.1 (Exact value for a certified rotation conjugacy).**
Put $D=\sum_i w_i\ell_{s_i}$ and $v=\sum_i w_i\tau_{s_i}/D$. Then
$V\ge v$ and $V\in K$. Equality holds exactly when a continuous Bellman
potential of the form $H(y)=kJ_i(y)+\beta_i$ on each $C_i$, with
$|k|\le 1/2$, satisfies

$$
 r_s(y)+H(f_s(y))\le v\ell_s+H(y)
 \qquad(s\in\mathcal S,\ y\in X).
$$

At equality every $1/2$-Lipschitz potential satisfying these
inequalities has this form. A finite linear feasibility test decides equality. If
$V>v$, a finite search computes the exact value and returns an
attaining physical period.

**Proof.** Let $f_w$ be the composed signed map and $R_w(y)$ the
total center gain from signed state $y$. Starting at $(y/2,-y/2)$ gives
terminal minimum $R_w(y)-|f_w(y)|/2$. Min-plus maps preserve coordinatewise
order and commute with common score shifts. Thus their compositions are
nonexpansive in the sup norm, and

$$
 \bigl|R_w(y)-W(w)\bigr|\le |y|/2+|f_w(y)|/2\le W .
$$

The comparison uses the same preselected Alice word at both starts.
For $Q_w=(q_{ij})_{0\le i,j\le1}$ the physical period rate is

$$
 \frac{\lambda_{\min}(Q_w)}{\ell(w)},\qquad
 \lambda_{\min}(Q_w)=\min\{q_{00},q_{11},(q_{01}+q_{10})/2\}.
$$

In $Q_w$, deleting cycles from a Bob path of length $k$ leaves at most
one edge. Each deleted loop or two-cycle costs at least
$\lambda_{\min}(Q_w)$ per traversal of $w$. Following a minimizing
cycle gives the opposite bound up to a bounded partial traversal of
that cycle. Consequently $W(w^k)/k\to\lambda_{\min}(Q_w)$.
Since $W(w)$ is the minimum entry of $Q_w$, it is at most
$\lambda_{\min}(Q_w)$. This proves that the supremum of finite word
rates equals the supremum of period rates. For the literal graph
pair, the length-$n$ maxima of $W(w)$ are superadditive by
concatenation, so their asymptotic rate is this supremum. Repetition
with a bounded final partial copy gives a period's rate at all
physical horizons.

A regular step is uncut and has input and output outside $E$. On
$X\setminus E$ the set $T^{-1}(E)$ is finite because $T$ is an isometry
on each $C_i$. For a regular block of length $n$, the phases of the
successive input states are the first $n$ iterates under rotation by
$a$. Regular blocks exist at every depth. Choose an initial phase whose
first $n+1$ iterates avoid $F\cup J(T^{-1}(E))$. Each step then stays
outside $E$, so induction applies the conjugacy throughout the block.

For a nonzero integer $m$, the modulus of the average of the character
$\exp(2\pi i m\theta/W)$ along $n$ iterates is at most
$2/(n|1-\exp(2\pi i m a/W)|)$, uniformly in the initial phase. By
trigonometric approximation the averages of continuous functions converge
uniformly to their normalized length integrals. Continuous upper and
lower bounds for each arc indicator, supported or tapered near its
endpoints as needed, give uniform convergence of the arc frequencies to
$w_i/W$. The center gain and duration per label of a regular block
therefore tend uniformly to $\sum_i w_i\tau_{s_i}/W$ and $D/W$,
respectively. Its rate tends uniformly to $v$. The comparison with
$W(w)$ and $\ell(w)\ge n$ give $V\ge v$.

For any $c\ge V$, the potential

$$
 H_c(y)=\sup_w\bigl(R_w(y)-c\ell(w)\bigr)
$$

includes the empty word and lies between $0$ and $W$. Each term is
$1/2$-Lipschitz by the same sup-norm comparison applied to two
center-zero starts. Hence $H_c$ is $1/2$-Lipschitz. Prefixing a label
gives $r_s(y)+H_c(f_s(y))\le c\ell_s+H_c(y)$. Conversely, a bounded
potential $H$ satisfying these inequalities bounds every centered gain by
$c\ell(w)+\operatorname{osc}H$. Applying this bound along repetitions
and using the free-endpoint comparison gives $V\le c$.

At $V=v$, take $H=H_v$. The same slack argument applies to any
continuous potential feasible at $v$. On $C_i$ the slack is
$v\ell_{s_i}-\tau_{s_i}+H(y)-H(f_{s_i}(y))\ge0$. The bijective
piecewise isometry $J$ preserves length, and $T$ agrees through $J$
with rotation away from finitely many states. Thus the two potential
integrals over the cells cancel. The total integral of the slack is
$vD-\sum_i w_i\tau_{s_i}=0$. On each closed cell the slack of its
chosen physical label is continuous, so it vanishes throughout the
cell, including both endpoints.

For the Lipschitz potential $H_v$, put $g=H_v\circ J^{-1}$ on the
circle outside $F$. It is Lipschitz on each arc in its real chart.
Away from the finitely many cuts and their preimages in the
conjugacy, $g(\theta)-g(\theta+a)=\tau_{s_i}-v\ell_{s_i}$ locally
on the arc for $C_i$. Differentiating where both derivatives exist
gives $g'(\theta)=g'(\theta+a)$ almost everywhere. This bounded
measurable derivative is constant almost everywhere by ergodicity
of the irrational rotation. Indeed invariance makes every nonzero
Fourier coefficient vanish because its rotation multiplier differs
from $1$, and the characters are complete in $L^2$. Absolute
continuity on each lifted arc gives $H_v(y)=kJ_i(y)+\beta_i$ with
the same slope $k$ in every chart and $|k|\le1/2$. Changing the lift
changes only the intercept. For any other continuous feasible
potential, subtract $H_v$. The difference is invariant along regular
steps by the same vanishing slack. A phase whose entire forward orbit
avoids $F\cup J(T^{-1}(E))$ exists by countability and is dense by the
arc frequency argument. Its preimage orbit is dense in $X$, so
continuity makes the difference constant.

For the equality test use $k,\beta_i$ as unknowns and impose the slope
bound and continuity at the physical cuts. For each label $s$,
refine $E$ by its guard endpoints in $X$ and the preimages of $E$
under its nonconstant affine pieces. Constant pieces use the value
of $H$ at their constant output. On each resulting subinterval the
Bellman inequality is affine in $y$, so impose it at the two endpoints.
The continuous values of $H$ at the physical cuts impose the
inequality for every label there as well. This is a finite system of
linear constraints with coefficients in $K$. Fourier–Motzkin
elimination with ordered-field arithmetic decides feasibility and
gives a solution in $K$ whenever a real solution exists. A solution
telescopes to $V\le v$, and rigidity supplies a solution if $V=v$.

If the system is infeasible, then $V>v$. For any $N\ge1$ compute the
maximal regular $N$-label rate $U_N^{\mathrm{reg}}$ by testing all
words of that length. A feasible start is found by pulling back the
open cell conditions and exclusion of $E$ at the terminal state under
the successive uncut affine maps. Equivalently, for each choice of open
cells along the word, intersect their affine preimages. These are
finite interval tests over $K$, and the gains and durations are constant
on each feasible word. Uniform arc frequencies give
$U_N^{\mathrm{reg}}\to v$. Search over $N$ and physical periods until
a witness of exact rate $L>U_N^{\mathrm{reg}}$ is found. The search
terminates by the period supremum and computes rates by the
two-state cycle-mean formula above.

Set $\alpha=U_N^{\mathrm{reg}}$ and

$$
 M=\max\bigl(0,\max_{s\in\mathcal S}(\tau_s-\alpha\ell_s)\bigr),
 \qquad C_0=(N-1)M,\qquad C=NM .
$$

Splitting a regular block into $N$-label blocks and a shorter tail
bounds its gain by $\alpha t+C_0$ in physical duration $t$.
With one subsequent step the bound is $\alpha t+C$, since every step
has gain at most $\tau_s$ for its label.

Every step which is strictly clipped, starts in $E$, or ends in $E$
is an event. Its output lies in the finite set

$$
 Y=E\ \cup\ \{f_s(e):s\in\mathcal S,\ e\in E\}\
     \cup\ \bigcup_{s\in\mathcal S} f_s(X\setminus I_s)
 \ \subseteq X\cap K .
$$

The last image contains at most two points per label, one for each
nonempty strict-clipping side. This set retains every physical step at
a closed guard endpoint, even when several uncut labels are available.
An excursion edge from a state in $Y$ is an actual nonempty word whose
first event occurs on its last step, ending in $Y$. Record its exact
gain and physical duration. Its gain is at most $\alpha t+C$.

The continuous signed map of the witness period has a fixed point in
$X$, obtainable over $K$ by solving its affine fixed-point equations
on its finitely many pieces. At a fixed point the period translates
both scores by the same center gain, so its virtual rate equals $L$
by the comparison with the physical start. This fixed-point
trajectory contains an event. Otherwise its repetitions would have
gain at most $\alpha t+C_0$ for arbitrarily large $t$. Cutting
immediately after an event and then at subsequent events gives a
closed excursion walk. Decomposition at repeated states yields a
simple cycle of rate at least $L$, since the walk's rate is the
duration-weighted average of the cycle rates.

Put $m=|Y|$. A simple cycle has at most $m$ edges. If its rate is at
least $L$, its duration is at most

$$
 T_*=\left\lfloor\frac{mC}{L-\alpha}\right\rfloor .
$$

The floor uses exact integer comparisons in $K$.

Enumerate the excursions from $Y$ up to this duration, checking their
exact signed trajectories, and maximize the rate over simple cycles
of total duration at most $T_*$. Positive integer label durations
make this enumeration finite. The witness ensures the maximum
$\lambda$ exists and $\lambda\ge L>\alpha$. Longer simple cycles
have rate below $L$, so all closed excursion walks have rate at most
$\lambda$. In an arbitrary trajectory, cut at each event and delete
cycles from the excursion walk. At most $m-1$ excursion edges remain,
in addition to the prefix through the first event and the regular
suffix. The gain above rate $\alpha$ is at most $C$ for each
retained excursion and the prefix, and at most $C_0$ for the
suffix. The deleted cycles contribute at most $\lambda$ times
their duration. Thus centered gain is bounded by $\lambda t+mC+C_0$,
also when there are no events. The physical payoff comparison gives
$V\le\lambda$. The concatenated maximizing cycle is a legal period
and returns to its initial signed state. Its repeated centered gain
gives physical rate $\lambda$, proving $V=\lambda\in K$. In the
equality branch $v\in K$ directly. $\square$

For partitioned translations with $J(y)=y\bmod W$, continuity forces
the affine expressions of Theorem 19.1 to join to one affine function
of $y$. Tightness then requires $\tau_{s_i}-v\ell_{s_i}$ to be constant
on cells with the same shift, equal to $-ka$ on the shift-$a$ side and
$-k(a-W)$ on the shift-$(a-W)$ side. The remaining Bellman inequalities
are checked at the clipped guard thresholds and the endpoints of $X$.
This recovers the partitioned translation test. The strict branch
extends the search of Theorem 16.1 by splitting also at endpoint
events, where physical uncut actions can exceed the regular rate.
For an exact return reduction with an invariant interval $[y_-,y_+]$
over $K$ containing the signed state zero, translate the phase by
$-y_-$ and use $W=y_+-y_-$. The physical start then has phase $-y_-$
and zero scores. In the proof the initial and terminal score
corrections are bounded by $\max(|y_-|,|y_+|)/2$ each, using the
untranslated signed scores. This allows the certificate to be
tested on the interval of §15 whenever the physical return labels
satisfy the conjugacy hypotheses.

**Proposition 19.2 (Four physical labels with reflected branches).**
Take $W=1$, $a=\sqrt2-1$, and let $J(y)=y$ on $(0,1/2)$ and
$J(y)=3/2-y$ on $(1/2,1)$, restricting these charts to the interiors
of the four cells below. With one Alice vertex, four unit-duration
loops and two complete Bob states, the following labels give a
physical game of value $0$. Put $k=1/4$.

| Label | Closed guard $I_s$ | Uncut signed action | Center gain $\tau_s$ |
| --- | --- | --- | --- |
| $1$ | $[0,1/2-a]$ | $y+a$ | $-ka$ |
| $2$ | $[1/2-a,1/2]$ | $3/2-a-y$ | $k(1/2-a)$ |
| $3$ | $[1/2,1/2+a]$ | $1/2+a-y$ | $k(1/2-a)$ |
| $4$ | $[1/2+a,1]$ | $y-a$ | $-ka$ |

**Proof.** For each row of the table take the cost matrix below with
that row's $l_s,b_s,\tau_s$ and constant term $\kappa_s$ in the uncut
action. The two formulas specify all four entries for each Alice loop.

$$
\begin{aligned}
 Q_s^{(+)}
 &=\begin{pmatrix}
 \tau_s+\kappa_s/2 & \tau_s-\kappa_s/2-l_s\\
 \tau_s+\kappa_s/2+b_s & \tau_s-\kappa_s/2
 \end{pmatrix}
 &&(s=1,4),\\
 Q_s^{(-)}
 &=\begin{pmatrix}
 \tau_s+\kappa_s/2-l_s & \tau_s-\kappa_s/2\\
 \tau_s+\kappa_s/2 & \tau_s-\kappa_s/2+b_s
 \end{pmatrix}
 &&(s=2,3).
\end{aligned}
$$

In the first matrix the column switches occur at $b_s,l_s$ and the
interior minimizing rows are $0,1$. In the second they occur at
$l_s,b_s$ and the interior minimizing rows are $1,0$. Thus the latter
two labels act on the physical score difference by reflection on a
guard of positive width. The same column minima give the exact
clipped extension and the half-distance penalty. Each closed cell
maps into $[0,1]$, so the clipped extension preserves $[0,1]$
on all four labels. The primitive Alice and Bob graphs are the loop
graph and the complete two-vertex graph, respectively.

The cut set is $E=\{0,1/2-a,1/2,1/2+a,1\}$. In circle coordinates the
arc images in physical cell order are $(0,1/2-a)$, $(1/2-a,1/2)$,
$(1-a,1)$ and $(1/2,1-a)$. On these four cells, adding $a$ in the
chart and applying the inverse chart gives the four displayed
actions, modulo the finitely many hits of $E$. At the middle
physical cut $y=1/2$, labels 2 and 3 are both uncut and send it to
$1-a$ and $a$, respectively. Both are allowable physical choices.

The widths are $1/2-a,a,a,1/2-a$, so $v=0$. The continuous function
$H(y)=k\min(y,1-y)$ has $H(y)-H(f_s(y))=\tau_s$ on each respective
closed guard. For any $y\in X$ and $p=p_s(y)$, use $f_s(p)=f_s(y)$
and the Lipschitz bound to get

$$
 r_s(y)+H(f_s(y))=H(p)-|y-p|/2\le H(y).
$$

This includes all four labels at all physical states. Theorem 19.1
therefore gives the free-endpoint value $V=0$. The uncut rate of §16
is also zero. The regular blocks give the lower bound in the limit,
and the same potential bounds every uncut block's gain by
$\operatorname{osc}H$ independently of its duration. Thus this
example gives $V=v_{\rm nc}<\max_s\tau_s$, an equality below the
upper envelope of §15.
The critical potential has slopes $1/4$ and $-1/4$ on the two halves
of the signed interval, with an arbitrary common additive constant.
$\square$

**Proposition 19.3 (A strict gap caused by a closed endpoint).**
Take $a=\sqrt2-1$, $b=1-a$ and the three closed guards
$[0,b-a]$, $[b-a,b]$ and $[b,1]$. Use the uncut maps $y+a$,
$2b-y$ and $1-y$, with gains $0,1,0$ and unit durations. With the
complete matrix realization above, the regular baseline is $a$
and the physical value is $1$.

**Proof.** On the open pieces the maps are conjugated to rotation
by $a$ by the charts $J(y)=y$ below $b$ and $J(y)=1+b-y$ above $b$.
The width of the second guard is $a$, which gives the baseline.
Repeating the second label takes the physical phase from $0$ to
$1$ and then to $b$. The first two center gains sum to $2-b/2$.
The signed phase stays at $b$ thereafter with unit gain, so the
free terminal payoff at time $n\ge 2$ is $n-b$. Every center gain
is at most $1$, giving the matching upper bound. The same label is
uncut at its fixed endpoint with rate $1$. This is an instance
where the regular block bound gives a strict comparison and the
block bound over all uncut paths gives equality. $\square$

The source problem is Meyerovitch–Young, arXiv:2603.21449v1, §6,
equation (6) and Question 6.1. The proofs use the two-state normal
form and period reduction of Proposition 15.1, the critical-potential
construction used in the partitioned rotation proof, and the
excursion argument of Theorem 16.1. The manuscript proof inputs are
`q61-reflected-rotation-proof.txt` and `q61-partitioned-rotation-proof.txt`.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

This section gives an ordinary proof for the stated subclass. Lean
formalization of the piecewise-isometric conjugacy and uniform visit
frequencies, the almost-everywhere derivative rigidity and exact
feasibility criterion, and the endpoint-inclusive excursion bound
and physical realizations remains pending. General
Meyerovitch–Young Question 6.1 remains open.

## 追加锚（本行以下为增补区）

## 20. Exact values for deterministic signed interval exchanges

Use the complete two-state min-plus model of §19 over
$K=\mathbb Q(\sqrt2)$. In the literal game Alice has one vertex,
chooses the entire loop word before Bob moves, and Bob minimizes over
paths with both endpoints free. The durations $\ell_s$ are one. We also
allow finite families of composable two-state return labels at a common
interface, with their actual positive integer durations and exact
min-plus products. For a return family, the result computes its physical
period-rate supremum. This gives the original game's value whenever a
reduction has established equality of the two suprema.

Write $x$ for the signed Bob score difference and suppose each actual
phase map $f_s$ preserves $X=[0,W]$, with $W\in K$ and physical start
$x=0$. In the notation of §19, label $s$ has closed guard $I_s$,
$p_s(x)=\operatorname{clip}_{I_s}(x)$, and

$$
 f_s(x)=\varepsilon_s p_s(x)+\kappa_s,\qquad
 r_s(x)=\tau_s-\tfrac12|x-p_s(x)|.
$$

For $W>0$, suppose the guard endpoints partition the interior of $X$
into open intervals with exactly one uncut label on each. The
corresponding open signed images have disjoint interiors and fill
$X$ up to finitely many points. Guards meeting $X$ in empty sets or
singletons are allowed. These hypotheses are finite tests over $K$.

**Theorem 20.1 (Exact value for a signed interval exchange).** Under
these hypotheses the physical value $V$ belongs to $K$ and can be
computed exactly in finite time. For $W>0$, let $c$ be the largest
regular component mean, computed as below. Then $V\ge c$. A finite
linear feasibility test decides $V=c$, allowing different means and
both periodic and minimal components. If $V>c$, a finite search also
returns an attaining physical period.

**Proof.** If $W=0$, every label leaves the phase at zero, so the exact
value is $\max_s r_s(0)/\ell_s$. Assume $W>0$. Let $R_w(x)$ denote the
center gain of a word from phase $x$ and let $W(w)$ be its actual
zero-start, free-endpoint payoff. By §19, min-plus nonexpansiveness
gives $|R_w(x)-W(w)|\le W$, and the supremum of $W(w)/\ell(w)$ agrees
with the period-rate supremum. In particular, if $V=c$, the potential

$$
 h(x)=\sup_w\{R_w(x)-c\ell(w)\}
$$

includes the empty word, takes values in $[0,W]$, and is
$1/2$-Lipschitz. Indeed each centered gain as a function of the
initial phase has this Lipschitz constant by comparing the two
virtual center-zero score vectors in sup norm. Prefixing a label
gives $r_s(x)-c\ell_s\le h(x)-h(f_s(x))$ for every $s$ and $x$.

Lift the signed exchange to two sheets by sending $(x,\sigma)$ to
$(f_s(x),\varepsilon_s\sigma)$ on the interior uncut branch. Use
$z=x$ for $\sigma=+1$ and $z=2W-x$ for $\sigma=-1$. In $z$ every
branch is a translation. Completing these open intervals by the
left-closed, right-open convention gives an auxiliary ordinary
exchange $T$ on $[0,2W)$ of rational rank at most two. The physical
maps keep every label at the closed guard endpoints.

Boshernitzan's Theorem 2.16 gives finitely many components, with a
single least period on each periodic component. To find the periodic
part, repeatedly work on the current invariant remainder. Concatenate
its finitely many half-open intervals by translations to obtain the
one-step restriction as another exchange over $K$. At rank one all
widths, hence all displacements, are integer multiples of a common
positive step obtained by clearing denominators in their rational
ratios. The exchange permutes cells of that exact grid, preserving
the offset in each cell, so the permutation gives all least periods.

At rank two clear denominators in the widths to put the rescaled
exchange in the integral pattern of Boshernitzan's (5.3) with
irrational parameter $\sqrt2$. Recompute $k_0$ from (5.5), the
maximum absolute $\sqrt2$ coefficient among the rescaled formal
cuts (including the total length) and branch translations.
For rescaled total length $D$, take an integer
$j>16k_0^2D(D+1)+4k_0$ and put
$H=\lfloor(q_{2j}-1)/(2k_0)\rfloor$, where $q_i$ are the continued
fraction convergent denominators. All comparisons and floors are
exact. Theorem 7.9 gives a periodic point of period at most $H$ if
any periodic point exists. For each $1\le m\le H$, split at the
preimages of the formal cuts at times $0,\ldots,m-1$. On each
half-open itinerary interval, $T^m$ is a translation, so zero
displacement gives its entire fixed set there. This includes fixed
intervals at the left edge and the right-hand choices at formal cuts.
Remove the union of these fixed sets, invariant under $T$ and
$T^{-1}$, and record the least period on the refined cells as the
smallest tested $m$ fixing them. Each nonempty pass removes *all*
remaining points of at least one original least period. The
restriction preserves least periods, so Theorem 2.16 ensures that
only finitely many passes are needed.

On a nonempty rank-two remainder with no detected periodic points,
Theorem 7.9 bounds the connection lengths by $(H^2+2H)k_0$. Iterate
each internal formal cut to that bound and collect the connections
between formal cuts. The partition by their union $C(T)$ and the
connected components of the interval transition graph give the minimal
components by Theorem 2.17 and Remark 2.18. Undo the concatenations
to recover the original chart intervals. Each minimal restriction,
concatenated in its own interval coordinates, is uniquely ergodic
with normalized length by Theorem 1.1. On the recorded periodic part,
refine each least-period set of period $p$ by the branch and chart
itineraries through times $0,\ldots,p-1$. This finite refinement gives
cycles of intervals with fixed label sequences because $T^p$ is the
identity on that set. On the open cells each step translates onto
the next cell, and the same translation pairs their one-sided
endpoints. [Boshernitzan, *Rank two interval exchange transformations*](https://doi.org/10.1017/S0143385700004521)

Project the component, periodic itinerary, and chart cuts of both
sheets to $X$, and include $0,W$ and all physical guard endpoints
in $X$. Denote this finite set by $E$. A step is regular if it is
uncut and both ends avoid $E$. A regular block stays in one lifted
component or periodic itinerary. Every other step is special, with
output in the finite set

$$
 Y=E\ \cup\ \{f_s(e):s\in\mathcal S,\ e\in E\}
       \ \cup\ \bigcup_{s\in\mathcal S} f_s(X\setminus I_s).
$$

The last union has at most two outputs per label. The sheet exchange
intertwines the lifted dynamics away from the cut orbits and preserves
both $\tau_s$ and $\ell_s$. It pairs the minimal length measures and
the periodic itineraries with equal means on the two orientations.
For a minimal component its mean is the ratio of the length integrals
of $\tau_s$ and $\ell_s$, evaluated by splitting at the label cuts.
For a periodic itinerary its mean is the sum of its cycle gains
divided by its duration. These are exact field numbers. Let $c$ be
their maximum and let $C$ be the union of the closures of the
physical open cells with mean $c$, called critical cells.

On a periodic itinerary the gain and duration differ from those of
whole periods by bounded remainders. For a minimal component, use its
concatenated coordinates and take the closure of the two-sided phase
and cell itineraries of points avoiding all forward and backward cut
orbits. Include the chart cuts and the extra cuts from $E$ in this
coding. The product of the closed phase interval and finite cell
alphabet over integer times is compact, and the shift on the closure
is a homeomorphism. Over any exceptional phase there are at most
two itineraries, since a translation and its inverse propagate the
side of approach through each finite window. A periodic itinerary in
the closure would have zero total translation over one period.
Its finite cell block is realized by an actual generic point, which
would then return to itself, contrary to aperiodicity. Thus an
invariant probability of the shift gives zero mass to the countable
collection of exceptional itineraries, since any atom of an
invariant probability of a homeomorphism is periodic. Off those
fibres the coding identifies the shift with the exchange, so the
unique invariant probability is the lift of normalized length.
Empirical averages of continuous cylinder weights converge uniformly
to their integrals. Otherwise a sequence of violating empirical
measures has a weak limit that is invariant by telescoping,
contradicting uniqueness. Every finite regular physical block has
an open set of starts with the same itinerary and hence occurs in
this coding. The duration weight is bounded below by one.

It follows that the largest regular $n$-step rate tends to $c$,
and the corresponding maximum on any nonempty union of components
tends to the largest mean there. For the lower bound, choose a
generic orbit of a maximizing minimal component or an interior
periodic orbit avoiding the cut orbits. Arbitrarily long regular
blocks from it also give $V\ge c$ by the free-endpoint comparison.
At each finite depth, regular feasibility is decided by intersecting
the open cell conditions pulled back by the successive affine
branches, with the terminal phase also avoiding $E$.

For later use, suppose every regular $N$-step block in a given
collection of components has rate at most $\alpha$. Put
$M=\max(0,\max_s(\tau_s-\alpha\ell_s))$. Chopping a regular prefix
into $N$-step blocks and a shorter tail bounds its excess over
$\alpha t$ by $C_0=(N-1)M$ in duration $t$. With one final special
step the bound is $C_1=NM$, since $r_s\le\tau_s$. An excursion is
a nonempty word starting at a point of $Y$ whose first special
step is its last. It ends in $Y$ and includes the case of a single
special step.

The equality test uses an interpolated potential $h_C$ on $C$ and
values $H(y)$ for $y\in Y$. Its unknowns are the nodal values of
$h_C$ and the values on $Y$, all in $[0,W]$. Identify shared
physical endpoint values and impose $H(y)=h_C(y)$ on $Y\cap C$.
On critical minimal cells the nodes are their endpoints. On
critical periodic cells include the endpoints and every point of $E$
or $Y$ on their closures. Add every isolated uncut special
source, found at a physical cut or an uncut preimage of $E$.
Clipped pieces have constant targets and rewards affine between
guard cuts, which are already included.

Refine these periodic nodes compatibly. Use the common refinement
of the periodic itinerary cycles and their mirror images under
sheet reversal, and take the seed nodes on both sheets. Transport
the seeds on each closed periodic cell through one full cycle, using
each cell's own affine extension at a shared boundary. In a cycle of
translated intervals this inserts the same finite list of offsets
in each interval. The return is the identity also at one-sided
endpoints. Including both mirror copies before projection gives a
physical subdivision whose periodic subintervals map onto
corresponding subintervals, with endpoint order reversed on a
reflected branch. This interpolation refinement leaves the event
sets $E,Y$ fixed.

Impose the following two families of linear inequalities.

1. For every physical action from $x\in C$, require
   $r_s(x)-c\ell_s\le h_C(x)-h_C(f_s(x))$ when its target is in
   $C$, and use $H(f_s(x))$ for the target otherwise. In the
   latter case the step is special. Split each source interval at
   its potential knots, the uncut preimages of target potential
   knots, the guard cuts, and the exceptional inputs. The
   inequality on each remaining open piece is affine, so impose
   both one-sided limits and test all actual labels at the
   isolated cut points.
2. For excursions from $y\in Y\setminus C$ to $y'\in Y$ of
   gain $g$ and duration $t$, require $g-ct\le H(y)-H(y')$.
   If $Y\setminus C$ is nonempty, choose $\alpha$ strictly
   between the largest noncritical mean and $c$. The uniform
   bounds give a finite search for $N$ with all noncritical
   regular $N$-step rates at most $\alpha$. Any regular prefix of
   such an excursion stays noncritical. The preceding block
   estimate gives $g-ct\le C_1-(c-\alpha)t$. For
   $t\ge(C_1+W)/(c-\alpha)$ this is at most $-W$, so the
   inequality is automatic. Enumerate shorter excursions from
   each such $y$ by evaluating actual trajectories over $K$.
   Positive integer durations make the enumeration finite.

Necessity at $V=c$ follows from the potential $h$ above. On each
critical minimal component, integrate the nonnegative Bellman slack
against length. Invariance cancels the potential terms and the
critical mean makes the integral zero. The slack vanishes on each
open branch by continuity. Differentiation gives
$h'(x)=\varepsilon_s h'(f_s(x))$ almost everywhere, so
$\sigma h'(x)$ is invariant in the lift. Ergodicity makes it
constant almost everywhere on that component, and absolute
continuity gives the affine pieces of $h$ on the critical minimal
cells. On critical periodic interiors summing the slack around a
cycle gives zero because the cycle excess at $c$ is zero. Assign
the original values of $h$ at every refined node. The regular
inequalities on periodic pieces extend from the paired nodal
inequalities by affinity, including the one-sided limits. For a
clipped piece the target is constant in $Y$ and the reward is
affine, so its nodal inequalities extend in the same way. An
isolated special source is itself a node. This gives family 1,
with $h_C=h$ on the critical minimal cells and $H=h$ on $Y$.
Telescoping the original $h$ gives family 2.

For sufficiency, split any trajectory into the prefix through its
first special step, successive excursions, and its regular suffix.
For an excursion starting in $C$, family 1 telescopes through its
regular part and the final special step. Its excess is at most the
starting $H$ minus the ending $H$, by the identifications on
$Y\cap C$. For other excursions family 2 gives this bound, including
the omitted long ones. These differences telescope along the
excursion walk. An initial or final regular block has bounded excess
by $h_C$ in the critical region and by the noncritical block bound
elsewhere. Adding the first special step costs at most a fixed
additional excess, also when the prefix consists of that step alone.
The same regular bounds apply if there are no special steps. Hence
the excess of every word over $c$ times its duration is uniformly
bounded, giving $V\le c$ by the physical comparison and repetition.
All coefficients of the finite test are in $K$, so ordered-field
linear elimination decides feasibility.

If the test fails, $V>c$. Enumerate finite-depth regular upper rates
and exact period rates until a regular $N$-step upper rate $\alpha$
is below the rate $L$ of a physical period. The convergence to $c$
and the period-rate supremum ensure termination. Apply the block
bound with this $\alpha$ to all regular blocks. The continuous
phase map of the witness period has a fixed point in $X$, which can
be found by solving the affine fixed-point equations on its finitely
many pieces. From this start the repeated period has centered rate
$L$ by the free-endpoint comparison. The orbit contains a special
step, since otherwise repetition would obey the regular bound at
$\alpha<L$. Cutting after each special step gives a closed
excursion walk. Its simple cycles have a duration-weighted average
rate of $L$, so one has rate at least $L$.

Every simple excursion cycle with rate at least $L$ has duration at
most $|Y|C_1/(L-\alpha)$, since it has at most $|Y|$ edges and each
edge has excess over $\alpha$ at most $C_1$. Enumerate the excursions
and simple cycles within this duration bound. The best rate
$\lambda\ge L$ exists by the witness, and any longer simple cycle
has rate below $L$. In an arbitrary excursion walk delete simple
cycles, each of weight at most $\lambda$ times its duration. The
remaining walk has at most $|Y|-1$ edges. These edges, the prefix
through the first special step, and the regular suffix together
contribute at most $\alpha$ times their duration plus
$|Y|C_1+C_0$. Thus $V\le\lambda$ by the physical comparison and
repetition. The maximizing excursion cycle returns to its initial
phase, and its repeated word attains rate $\lambda$ with physical
free endpoints by the same comparison. All gains and durations in
this finite search are exact, so $V=\lambda\in K$. $\square$

**Proposition 20.2 (A forced interior value on a reflected cycle).**
Take $W=5/2$, $a=\sqrt2-1$, one Alice loop per row, and unit
durations. Use the closed guards, uncut maps, and gains below.
The complete matrices are obtained from the formulas in the proof
of Proposition 19.2 by reading off $l_s,b_s,\varepsilon_s,\kappa_s$
and $\tau_s$ from each row. Use the positive-sign formula for every
singleton row.

| Label | Closed guard | Uncut map | Center gain |
| --- | --- | --- | --- |
| $A$ | $[0,1/2]$ | $3/2-x$ | $-1/8$ |
| $F$ | $[1/2,1]$ | $x$ | $-1/16$ |
| $B$ | $[1,3/2]$ | $3/2-x$ | $1/8$ |
| $R$ | $[3/2,5/2-a]$ | $x+a$ | $-a/8-1/32$ |
| $S$ | $[5/2-a,5/2]$ | $x+a-1$ | $(1-a)/8-1/32$ |
| $P$ | $\{0\}$ | $x+1/2$ | $0$ |
| $Q$ | $\{1/2\}$ | $x-1/2$ | $0$ |
| $D$ | $\{0\}$ | $x+1/4$ | $1/16$ |
| $N$ | $\{0\}$ | $x+7/4$ | $-5/32$ |
| $G$ | $\{2\}$ | $x-15/8$ | $7/32$ |

The game has $V=c=0$. At threshold zero every Bellman potential
must satisfy $h(0)=h(1/2)$ and $h(0)-h(1/4)\ge1/16$.
Consequently endpoint interpolation on the critical cell $[0,1/2]$
fails. The special output $1/4$ supplies an interior node, and its
reflected partner is $5/4$.

**Proof.** All guard images lie in $X$, so their clipped extensions
preserve $X$. The interiors for $A,B$ exchange by reflection, $F$
fixes $(1/2,1)$, and $R,S$ rotate $(3/2,5/2)$ by $a$ modulo one.
Their means are $0,-1/16,-1/32$, respectively, since the rotation
pieces have widths $1-a,a$. The singleton guards preserve the
interior exchange. The zero-gain arrows of $P,Q$ force equality of
the endpoint values of the $A$ cell. The arrow of $D$ forces the
drop at $1/4$. The two inequalities along the critical $AB$ cycle
are tight, giving $h(3/2-x)=h(x)+1/8$ on $[0,1/2]$ and pairing
the two interior data.

One global certificate is

$$
 h(x)=
 \begin{cases}
 |x-1/4|/4 & 0\le x\le1/2,\\
 1/16+(x-1/2)/4 & 1/2\le x\le1,\\
 1/8+h(3/2-x) & 1\le x\le3/2,\\
 3/16+(x-3/2)/8 & 3/2\le x\le5/2.
 \end{cases}
$$

It is continuous and $1/4$-Lipschitz. On their guards $A,B$ are
tight, $F$ has slack $1/16$, and $R,S$ have slack $1/32$ since the
slope there is $1/8$. For $P,Q,D,N,G$ the differences
$h(x)-h(f_s(x))$ at their singleton guards are, respectively,
$0,0,1/16,-5/32,7/32$. At any clipped input $x$, the output is
$f_s(p_s(x))$ and the guard inequality bounds
$r_s(x)+h(f_s(x))$ by $h(p_s(x))-|x-p_s(x)|/2\le h(x)$.
Thus the certificate
bounds the physical value above by zero. Starting at phase zero,
$AB$ visits $3/2$ and then returns to zero with zero net gain.
The physical free-endpoint payoff of $(AB)^n$ is zero for every
$n\ge1$, giving the matching lower bound. $\square$

Meyerovitch–Young's equation (6) defines the offline free-endpoint
maximin. Their Question 6.1 asks for finite-time exact value recovery
and field membership for arbitrary primitive input graphs with costs
in $K$. Theorem 20.1 addresses the deterministic signed uncut exchange subclass
of the two-state reduction, with all physical closed choices.
The unrestricted question, including overlapping uncut interiors
and arbitrary primitive graphs, remains open. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The game reduction is an ordinary mathematical proof based on
q61-uncut-interval-exchange-exact-proof.txt and
q61-orientation-lift-unequal-mean-proof.txt. The independent audit
at consensus-rnd/sshx/q61-uncut-iet-periodic-01a1da1d-20261129/attempt-1/result.json
approved the decomposition and feasibility proof and reproduced
the physical matrices and certificate of Proposition 20.2 in
exact arithmetic. Lean formalization of this extension remains
pending.

## 追加锚（本行以下为增补区）

## 21. Legal Alice fibres and periodic attainment

Use the offline game of §20 with one common pair of Bob states, all
four Bob transitions available at each move, and both Bob endpoints
free. Let Alice's finite graph be strongly connected and have a
nonempty closed walk. Each legal edge $e:v\to v'$ has a complete
cost matrix over $K=\mathbb Q(\sqrt2)$ and duration $\ell_e=1$.
Give each $v$ a compact interval $X_v$ over $K$ containing zero,
with $f_e(X_v)\subseteq X_{v'}$ for each edge. On each open guard
cell of the disjoint union of the fibres assume there is exactly one
legal uncut label and that the open isometric images partition the
union up to finitely many points. Use the actual maps and all legal
labels at closed guards, including overlaps and singleton guards.

**Corollary 21.1 (Exact value on legal Alice fibres).** Under these
hypotheses the value $V$ belongs to $K$ and is computable in finite
time. If there is a positive-length fibre, the equality LP at the
largest regular mean $c$ decides $V=c$. In the strict case $V>c$ the
finite search also gives an attaining legal period.

**Proof.** Write $P(w)$ for the true free-endpoint Bob minimum and
$G_w(x)$ for the center gain from $(x/2,-x/2)$ at the starting Alice
vertex of $w$. Put $B_0=\max_v\max_{x\in X_v}|x|$. Monotonicity and
translation equivariance of the min-plus maps bound the difference
of terminal centers from virtual and zero starts by $B_0/2$.
The zero-start terminal center differs from its minimum by at most
$B_0/2$. Thus $|G_w(x)-P(w)|\le B_0$. A nonempty closed word $q$
maps its starting fibre continuously into itself. A fixed phase
$x_*$ can be found over $K$ by solving its piecewise-affine fixed-point
equations. Since $G_{q^m}(x_*)=mG_q(x_*)$, the physical period rate
is $R(q)=G_q(x_*)/\ell(q)$.

Let $M$ bound the absolute one-step costs and $D$ be the maximum
shortest Alice connector length. For a legal word $w:v\to v'$, take
an actual connector $z:v'\to v$ of length $d\le D$. Every Bob path
on $wz$ restricts to paths on $w$ and $z$, so

$$
P(wz)\ge P(w)+P(z)\ge P(w)-Md,\qquad
R(wz)\ge \frac{P(w)-Md}{\ell(w)+d}.
$$

The latter bound follows by applying the same restriction inequality
to repeated copies. With $\rho=\sup_q R(q)$ over nonempty closed
words this gives $P(w)\le \rho\ell(w)+D(M+|\rho|)$. Conversely, at
every sufficiently large horizon, take full copies of any $q$ and a
partial copy, preceded by a legal connector if Alice's start is
prescribed. The connector and residual copy cost at worst a bounded
amount by the restriction inequality. This proves $V=\rho$ across
all physical horizons. At $V=c$ the Bellman potential

$$
h_v(x)=\sup_{w\text{ from }v}\{G_w(x)-c\ell(w)\},
\qquad 0\le h_v(x)\le B=B_0+D(M+|c|)
$$

includes the empty word. Comparison of two virtual starts makes
$h_v$ $1/2$-Lipschitz on each fibre. Prefixing a legal edge gives
$r_e(x)-c\ell_e\le h_v(x)-h_{v'}(f_e(x))$.

Concatenate the positive-length charts $(v,\sigma)$ with coordinate
slope $\sigma\in\{1,-1\}$. An uncut edge with sign $\varepsilon_e$
sends sheet $\sigma$ to $\varepsilon_e\sigma$, giving the translation
exchange of §20 over $K$. Use its component decomposition and
uniform regular-block bounds. Compute each mean as gain divided by
duration, using period sums or length integrals. Let $c$ be the
largest mean and $C$ the tagged union of the closed critical cells.
Arbitrarily long regular blocks at this mean and the comparison with $P$ give
$V\ge c$. Let $E$ contain the projected cuts, guard endpoints, fibre
endpoints and all singleton fibres. A step is regular when it is
uncut and both ends avoid $E$. All other steps are special. Let $Y$
be $E$ together with all tagged special outputs, a finite set since
strict clipping has constant outputs.

In the LP, give $h_C$ the compatible interpolation nodes of §20
with shared endpoint values within each fibre. Take the nodal values
and $H$ on $Y$ in $[0,B]$, agreeing on $Y\cap C$.
Impose the Bellman inequality for every legal step from $C$, using
$h_C$ on $C$ and $H$ for other targets. Split at source knots,
preimages of target knots, guard cuts and exceptional inputs. Test
both affine limits and the actual labels at the cut points.
An excursion starts in $Y$ and ends at its first special step.
For excursions from $y\in Y\setminus C$ to $y'\in Y$ require
$g-ct\le H(y)-H(y')$, where $g$ is the gain and $t$ the duration.
At every $y\in E\setminus C$ include **every** legal outgoing
step. Each is a one-step excursion, even when every open cell is
critical. At other starts outside $C$, the regular prefix stays
subcritical. Choose $a_0<c$ above the largest subcritical mean
when such cells exist. The uniform block bound, plus the bounded
final step, gives $g-ct\le C_1-(c-a_0)t$ for a computable $C_1$,
also for an empty regular prefix. Enumerate through
$\lfloor(C_1+B)/(c-a_0)\rfloor$. Longer excursions have excess
strictly below $-B$.

Necessity follows from $h_v$ and the interpolation proof of §20,
which applies within the tagged charts. On critical minimal cells
the invariant lifted derivative gives the affine pieces. On
critical periodic cells transport the nodes around the cycle and
interpolate the original nodal values. Sufficiency follows by
telescoping over the excursions, using the critical inequalities
or the subcritical bound on the outer regular blocks. This bounds
total excess uniformly, giving $V=c$. Exact linear elimination over
$K$ decides feasibility.
If the LP fails, find a regular-block upper rate $\alpha$ strictly
below a witnessed period rate $L$, as in §20. With $C_1$ now bounding
excursion excess over $\alpha$ times duration, any simple excursion
cycle of rate at least $L$ has duration at most
$|Y|C_1/(L-\alpha)$. The fixed-phase witness must use a special step
by the regular bound at $\alpha$. Its excursion walk has rate $L$,
so one of its simple cycles has rate at least $L$. Deleting simple
cycles from arbitrary excursion walks leaves a bounded number of
excursions, each with bounded excess over $\alpha$ times duration.
This proves the upper bound given by the largest enumerated rate.
All concatenations use the exact tagged states. If every fibre is a
point, ordinary maximum cycle mean on the legal graph gives $V$ and
an attaining cycle directly. $\square$

**Singleton example.** Take vertices $a,b$ and one unit edge for
each ordered pair. Use $X_a=[0,1]$, $X_b=\{0\}$ and row min-plus
matrices

$$
Q_{aa}=\begin{pmatrix}0&0\\1&0\end{pmatrix},\qquad
Q_{ab}=Q_{ba}=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad
Q_{bb}=\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

With phase equal to the first score minus the second, $aa$ fixes
$[0,1]$ with zero gain. The zero matrices reset to phase zero with
gain $-|x|/2$. Hence the sole open physical cell is critical with
$c=0$ and $C$ is the $a$ fibre. Dropping the singleton-source
constraints makes $h_C=H=0$ feasible. The singleton loop $bb$ fixes
$(b,0)$ and gains one, so its required constraint is
$1\le H(b,0)-H(b,0)=0$. Repeating $bb$ guarantees one per turn and
all cost entries are at most one, giving $V=1$.

**Corollary 21.2 (Deciding periodic attainment).** Under the same
hypotheses one can decide whether a legal periodic Alice word
attains $V$ and recover such a word when one exists.

**Proof.** The strict and all-point cases already give periods.
At $V=c$ take a feasible LP solution over $K$. The nonnegative
regular slacks sum to zero on a critical periodic orbit and
integrate to zero on a critical minimal component by length
invariance. In the latter case continuity gives tightness on each
regular branch. At a fixed phase of an attaining closed word, an
all-regular orbit closes on the lift after at most two traversals
and belongs to a critical periodic band. Such a band gives a legal
maximizer by choosing a phase avoiding the finitely many cut
preimages in its period. If the orbit uses a special step, rotate
to its output and cut into excursions. Their slacks sum to zero.
Conversely, a directed cycle of tight excursions on $Y$ concatenates
at matching tagged phases. Each excursion has positive duration,
and the fixed-phase comparison transfers its rate to free Bob
endpoints.

To decide a tight excursion from $y$ to $y'$, check every outgoing
step at $y\in E$. At $y\in Y\setminus(C\cup E)$ use the inclusive
duration cutoff above. At a critical periodic start outside $E$,
test final steps after $0,\ldots,p-1$ regular steps of its lifted
period $p$, stopping after checking the first source where the
unique uncut step would land in $E$.

At a critical minimal start outside $E$, affine tests give the
possible final-step sources for each $y'$. Require an actual legal
special edge to the tagged $y'$ with zero slack. These source sets
are finite unions of intervals with exact endpoint membership and
isolated $K$ points. The finite mandatory-stop set consists of
uncut affine preimages of $E$ in the open cells. In the restricted
minimal chart insert the lifted start and all lifted isolated
opportunities and stop sources in that chart as internal formal
cuts, since chart boundaries project into $E$. Retain the old cuts
and split the images coherently to preserve the auxiliary map.
The added cuts are used only for this orbit calculation. Recompute
Boshernitzan's connection bound for the refined exchange. Its widths
are in $K$ and rank one would give a finite grid permutation,
contradicting aperiodicity.
By Definition 2.7 and Theorem 7.9, any positive-time hit from the
start cut to a query cut is bounded by the computed connection
bound. Check time zero too. [Boshernitzan, *Rank two interval exchange transformations*](https://doi.org/10.1017/S0143385700004521)

If a stop occurs, the physical prefix agrees with the auxiliary
orbit up to its first stop source. Test every final-step option
through that source inclusive, including the uncut edge into $E$.
If no stop occurs, the physical regular orbit follows the exchange
indefinitely. Its forward orbit is dense in the minimal component
by Theorem 2.16 and (2.4), so it visits every opportunity containing
an open subinterval of that chart. The isolated opportunities were
decided by the connection bound. Exact simulation recovers witnesses
for the certified interval visits. This decides every edge of the
finite tight-excursion graph and hence the cycle criterion. $\square$

For a finite return model, use each label's summed physical duration
in the rates and cutoffs, with $D$ in physical time and $M$ bounding
connector costs per unit duration. The algorithm computes the
model's closed-word rate supremum and decides its attainment there.
An optimal period expands to an original maximizer
when its labels are genuine composable returns preserving the payoffs
and the two rate suprema agree. A negative answer transfers only if
an original attaining period would yield one in the return family.

## 追加锚（本行以下为增补区）

## 22. Undecidability of exact value with a fixed payoff alphabet

Use the offline value of Meyerovitch and Young [1, arXiv:2603.21449v1,
equation (6) and Question 6.1]. Alice chooses the whole legal word
before Bob minimizes over walks with both endpoints free.
[Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

**Theorem 22.1 (Exact value and zero comparison).** There is a
computable reduction from deterministic CM2 halting to finite games
with primitive Alice, complete nine-state Bob including loops, and
payoffs in a single fixed finite subset of $K=\mathbb Q(\sqrt2)$.
Every output game has $V\in K$. It has $V>0$ if the machine halts
and $V=0$ otherwise. Under computable many-one reductions, $V>0$
is r.e.-complete and $V=0$ is co-r.e.-complete for primitive Alice
and complete nine-state Bob with payoffs in $K$. The hardness
reductions land within the promise $V\in K$. Even under that
promise, no algorithm always terminates and computes $V$ exactly
in a representation with decidable zero comparison.

**Proof.** Use deterministic CM2 halting from two zero counters
as in §8. Dudenhefner [5, Definition 2 and Theorem 6] gives the
instruction semantics and undecidability via universality. The
many-one reductions cited in [6] and the normalization in §8
give hardness for the zero-counter start. Direct simulation gives
recursive enumerability. [Dudenhefner, FSCD 2022](https://doi.org/10.4230/LIPIcs.FSCD.2022.16)

Take the compiler of §8 with the four marked $C\to P$ branches
replaced by the rank-one matrices $R_q(i,j)=\bar q-q_i$ of §13
at reward zero. Keep the negative all-pairs connectors unmarked
and multiply every simulation matrix by three, writing $M_e$
for the result. In the unscaled coordinates the reset loses
$\operatorname{mean}_i(A_i-q_i)-\min_i(A_i-q_i)$ in mean,
so it preserves the original singleton tight guard and sends
every input to a scalar vector. Every simulation edge has
nonnegative mean loss. Call a legal word from $P$ whose only
mark is its last edge a segment. It ends at $P$ and sends raw
zero to $g_S\mathbf1$ with $g_S\le0$. If $g_S=0$, telescoping
forces every edge to be tight, and the exact guards in §8 force
the prelude and CM2 computation to reach $H$ before cleanup.
Conversely a halting computation lifts via the half-open
representatives of §8 to a zero-loss segment. The tight preparation
loops at $P$ give unmarked words of every length with payoff at
least $-2$.

By the fixed templates of §8 and the four reset matrices, the
scaled entries lie in a fixed finite subset of $\mathbb Z[\sqrt2]$.
Fix a positive integer $D$ bounding their absolute quadratic
conjugates, using $|a|+2|b|$ for each entry $a+b\sqrt2$.
For a segment of length $n$, $g_S$ is the cost of a minimizing
Bob walk, so $|\overline{g_S}|\le nD$, where the bar denotes
quadratic conjugation. For $g_S\ne0$, the norm
$g_S\overline{g_S}$ is a nonzero integer. Consequently

$$
g_S<0\quad\Longrightarrow\quad g_S\le -\frac{1}{Dn}.
$$

For each unmarked edge give Alice two parallel copies, with
clock displacement $d\in\{\theta,\theta-1\}$ for
$\theta=\sqrt2-1$. In the clock state order $(+,-,m)$, use
the matrices

$$
L_d=\begin{pmatrix}d&3&d\\3&-d&-d\\3&3&0\end{pmatrix},
\qquad L_{\mathrm{mark}}(u,v)=a_u+s_v,
\qquad a=(3,3,0),\quad s=(0,1,1).
$$

From any clock input $A$ the mark outputs $s$ plus the scalar
$\min_u(A_u+a_u)$. In a length-$n$ segment started at $s$, let
$T_j$ be the sum of the first $j$ displacements. The two diagonal
paths give clock scores at most $T_j$ and $1-T_j$. The incoming
edges to $m$ and its zero-cost loop therefore bound the clock gain
$k_S$ at the mark by

$$
k_S\le
\min\left(1,\min_{1\le j<n}\min(T_j,1-T_j)\right),
$$

with the bound $1$ when $n=1$. Since $T_j\equiv j\theta\pmod1$,
$\min(T_j,1-T_j)\le\operatorname{dist}(j\theta,\mathbb Z)$.
For $n\ge2$ the $n$ points $0,\theta,\ldots,(n-1)\theta$ modulo
one have a circular gap of length at most $1/n$. Its endpoints
give some $1\le j<n$ with $\operatorname{dist}(j\theta,\mathbb Z)
\le1/n$. Thus $k_S\le1/n$ for every decoration. To get positive
gain, choose the displacements that give $T_j=\{j\theta\}$.
After each unmarked step the scores are exactly $T_j$, $1-T_j$
and the running minimum in the displayed bound through step $j$.
All other candidates in the update are at least $3$ because the
previous scores are nonnegative. Irrationality gives a positive
running minimum, which the mark reads from $m$. With no unmarked
steps the mark reads the initial $m$ score of $1$.

Take Bob's nine states to be the pairs $(i,u)$ of simulation
and clock states, with every directed transition present. Fix
$\varepsilon=1/(2D)$ and use the payoff

$$
M_e(i,j)+\varepsilon L(u,v)
$$

on $(i,u)\to(j,v)$, where $L$ is the clock matrix of the chosen
Alice edge. The connectors keep Alice primitive, and the two
finite matrix alphabets make the payoff alphabet fixed across
all machines. For a fixed Alice word, the choices of a Bob
walk in the two factors are independent, so the endpoint
scores factor additively from physical zero or any separable
initial scores. In particular, after each mark the combined
scores are a scalar plus the profile $\varepsilon s$ repeated
at each simulation state. A complete segment from that profile
adds exactly $G_S=g_S+\varepsilon k_S$ to the scalar. For
$g_S<0$ this gives $G_S\le-(1/D-\varepsilon)/|S|<0$.
A segment with $g_S=0$ admits the positive clock decoration.

Let $\rho=\max\{0,\sup_S G_S/|S|\}$ over the decorated segments.
For any initial Alice phase, the prefix through the first mark
has scalar at most zero, by the simulation mean bound and the
clock's zero-cost loop at $m$ from physical zero. The suffix
after the last mark adds at most $\varepsilon$ to the terminal
minimum, since the simulation mean cannot increase and the
clock score at $m$ starts at $1$ and cannot increase. A word
without marks has payoff at most zero by the same mean and
loop bounds. Summing the complete segment gains gives
$W(w)\le |w|\rho+\varepsilon$.

For the lower bound, repeat any segment from the profile
$\varepsilon s$. Each full copy adds $G_S$ and the last partial
copy has bounded cost for that segment. By monotonicity and
shift equivariance the whole word's payoff changes by at most
$\varepsilon$ on replacing the profile by physical zero.
The unmarked preparation words give rate at least zero by
choosing the half-open clock rotation, which has nonnegative
scores from $s$ and hence scores at least $-1$ from clock zero.
Thus $V=\rho$. The connector argument of §2 gives the same
value from every prescribed Alice start.

In the nonhalting case this formula gives $V=0$. In the halting
case a positive segment rate $r$ exists. Every length-$n$
segment has rate at most $\varepsilon/n^2$, so only finitely
many segments can match or exceed $r$. The supremum is then a
maximum of rates in $K$, attained by repeating a maximizing
segment. This establishes the promise and both hardness
directions. An exact output with a decidable zero test would
decide CM2 halting.

For the semidecision bounds on the entire stated input class,
let $A_n=\max_{|w|=n}W(w)$. Choose a common connector length
$h$ for Alice and let $C_0$ bound the absolute costs. Section 2
gives $V\ge (A_n-hC_0)/(n+h)$. Let $B$ bound the maximum
difference between two entries in the same row of any payoff
matrix. After a nonempty prefix $u$ the endpoint scores are
between $W(u)$ and $W(u)+B$. Splitting any word at time $n$
therefore gives $A_{n+m}\le A_n+A_m+B$, and iteration gives
$V\le(A_n+B)/n$. Both bounds are computable over $K$ and
converge to $V$. Enumerating the lower bounds semidecides
$V>0$. Enumerating both bounds semidecides $V\ne0$ by finding
a positive lower bound or a negative upper bound. $\square$

This ordinary mathematical proof answers the exact-computation
part of Question 6.1 in the negative. The question of field
membership for arbitrary primitive inputs remains open here.
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 23. Deciding the closed threshold with a discrete linear projection

The decision problem in this section is survival from some real state
in some phase. The game application decides the closed comparison at
the assignment cap for the rectangular translation construction of §2
and §8, using the prior zero-cap construction specified below.

**Definition 23.1 (Closed guarded translations).** Put
$K=\mathbb Q(\sqrt 2)$. Let $S\subset\mathbb R^2$ be a compact
$K$-polyhedron and let the phase graph be finite. Each edge $e:p\to q$
has an effective source guard $G_e\subseteq S$, given by finitely many
weak affine inequalities over $K$, and a shift $d_e\in K^2$ with
$G_e+d_e\subseteq S$. At any $x\in G_e$ the edge sends $(p,x)$ to
$(q,x+d_e)$. The guards may be empty or lower-dimensional. A finite
union of such guards is represented by parallel edges with the same
shift, one per piece. Any real point of $S$ in any phase is an allowed
start. A state is immortal if an infinite legal trajectory starts
there. Write $\Gamma=\sum_e\mathbb Z d_e$ and
$\rho=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\Gamma$.

**Lemma 23.2 (Finite sheets and endpoint starts).** Suppose that a
nonzero $K$-linear form $\ell:K^2\to K$ has discrete image
$\ell(\Gamma)$ in $\mathbb R$. One can effectively choose invertible
$K$-linear coordinates $(t,y)$ and $\gamma\in K_{>0}$ so that every
trajectory is represented on a finite set of sheets by
$y=r+j\gamma$, where $0\le r\le\gamma$ is invariant and $j$ is an
integer in a fixed finite range. For each fixed real $r$, survival on
the sheets is equivalent to survival from a $t$-coordinate in a
computable finite list of affine functions $a(r)$ over $K$.

**Proof.** If a form is only known to exist, enumerate the nonzero
$K$-linear forms. Its image is discrete exactly when all projected
shifts vanish or their ratios to one nonzero projected shift are
rational. Rational ratios give a common positive step after clearing
denominators. An irrational ratio generates a dense subgroup with
the chosen nonzero shift. Use a qualifying form as the $y$-coordinate
and complete it to an invertible coordinate change. Clearing the
rational denominators gives $\gamma>0$ in $K$ with all $y$-shifts in
$\gamma\mathbb Z$. If the image is zero, use $\gamma=1$.

Find a rational box containing the transformed $S$ by enlarging
boxes and testing feasibility of a violation of each bound. The box
bounds $j$ uniformly over $0\le r\le\gamma$. The two included residue
endpoints duplicate the representations of points with $y$ in
$\gamma\mathbb Z$. Each edge changes $j$ by a fixed integer, so include
$j$ in the phase. Substitution of $y=r+j\gamma$ into the guard gives
affine lower and upper bounds on $t$ over $K$, together with affine
tests on $r$ alone. The same holds for the validity of a point on a
sheet of $S$. Add the common rational box bounds on $t$ to the lists.
At fixed $r$ each effective edge guard is empty or a closed interval
$[l_e,u_e]$, including the possibility $l_e=u_e$.

For a phase $p$ on a sheet, let $X_p$ be the set of immortal
$t$-coordinates at this $r$. The set of starts admitting a legal
prefix of length $N$ is a finite union of closed subsets of the
compact slice. Finite branching gives an infinite legal path from
each start belonging to these sets for all $N$. Thus $X_p$ is compact.
For an edge $e:p\to q$ with nonempty guard and $t$-shift $s_e$, the
compact set of starts allowing an infinite path with first edge $e$ is

$$
Y_e=[l_e,u_e]\cap(X_q-s_e).
$$

If each nonempty $Y_e$ misses $l_e$, the minimum of $t-l_e$ over
each such set is positive. Their finite collection has a common
positive lower margin. Start an infinite path at the least $t$ in
the union of the $X_p$. Every source along this path belongs to the
corresponding $Y_e$. Decreasing every $t$ on the path by the same
positive amount smaller than the margin preserves every lower and
upper guard bound and every translation. This contradicts the
choice of least $t$. Hence some $Y_e$ contains $l_e$. That endpoint
is one of the affine lower bounds evaluated at $r$. The list of
all such affine lower bounds supplies the asserted starting
coordinates, including singleton guards. $\square$

**Lemma 23.3 (Rotation coding and finite boundary exceptions).**
For each affine starting function $a$ of Lemma 23.2, there is an
effective finite alphabet for a graph on integer indices with
finitely many vertex types per index and uniformly bounded index
jumps. At each real residue $r$, the graph contains every trajectory
starting with $t=a(r)$ and every path in it is a legal trajectory
from its own start. The word coding this graph differs at finitely
many indices from a half-open coding of the two-sided rotation by
$\beta=\sqrt 2-1$. Every factor of the half-open word occurs with
bounded gaps in both directions. At $r_0\notin K$, the factor language
through any fixed finite length is locally constant in $r$. Each
specified factor at $r_0$ has a common open witnessing arc and a
common gap bound on a neighbourhood of $r_0$.

**Proof.** Choose an integer $D>0$ clearing the coefficients of
the $t$-shifts in the basis $(1,\beta)$. Use the entire translated
module $a(r)+D^{-1}(\mathbb Z+\beta\mathbb Z)$ inside the domain.
Its coordinates have the unique form

$$
t=a(r)+\frac{k+\{n\beta\}}{D},\qquad n,k\in\mathbb Z ,
$$

where $\{\cdot\}$ denotes fractional part. Irrationality gives
uniqueness, and the bounds on $t$ and on $a(r)$ give a finite range
of $k$ uniformly in $r$. The vertex types consist of the phase,
sheet and $k$. A shift $(A+B\beta)/D$ sends

$$
(n,k)\longmapsto
\bigl(n+B,\ k+A+\lfloor B\beta+\{n\beta\}\rfloor\bigr).
$$

The source letter records valid vertex types and outgoing edges
with their target types and index jumps. An edge is present if the
source letter permits it and both endpoints are valid. The letter
depends on comparisons of $\{n\beta\}$ with finitely many affine
functions of $r$ over $K$, on the floor cuts in this update, and on
affine tests in $r$ alone. All original guard tests are weak
inequalities evaluated at their actual values.

At fixed $r$, use the cuts in $[0,1]$, including $0$ and $1$, and
define a half-open coding by the limit from increasing rotation
phase at each cut on the circle. Call the resulting two-sided
word the bulk word. A phase-dependent cut can be hit by at most
one index because $n\mapsto\{n\beta\}$ is injective. The actual
word may differ from the bulk word at these finitely many indices.
Tests independent of the rotation phase are evaluated at their
actual parameter values in both words.

A window of length $b$ in the bulk coding is constant on the
half-open partition obtained by shifting all cuts by $-i\beta$
for $0\le i<b$ modulo one. Every nonempty cell has positive
length, so each occurring factor has an open witnessing arc.
Finitely many inverse iterates of any such arc cover the circle
by density of the forward orbit and compactness. This gives a
bound on the wait from any starting index for an occurrence,
hence bounded gaps in both directions.

For finitely many window lengths, the circular order of the shifted
cuts, including their positions relative to the cut at zero, can
change only at coincidences of affine expressions modulo an
integer. A coincidence is either an identity or has its parameter
in $K$. Near $r_0\notin K$ the nonidentical cuts keep their order,
identical cuts may be kept as one, and the tests in $r$ alone keep
their truth values. The cells therefore give the same factors.
For a specified factor, an open arc with closure in the interior
of a witnessing cell at $r_0$ remains in its corresponding cell
nearby. The finite inverse-iterate cover for that arc gives the
same gap bound throughout the neighbourhood. $\square$

**Proposition 23.4 (Finite automata for crossings).** Fix an integer
$J\ge1$ bounding the absolute index jumps in Lemma 23.3. A block of
length at least $2J$ is right-crossable if its induced graph has a
directed path from a valid vertex in its first $J$ columns to a
valid vertex in its last $J$ columns. Left crossing reverses the
roles of the two strips. Include all blocks of length less than
$2J$ in both languages. The two languages are factorial and
effectively regular. At any fixed real residue, the actual graph
has an infinite path if and only if it has a directed cycle or
all factors of its bulk word belong to one of the two crossing
languages.

**Proof.** For a long subblock $[a,b]$ of a right-crossable block,
take a witnessing path in the full block. Its starting index is
at most $a+J-1$ and its ending index is at least $b-J+1$.
Stop at the first hit at or above $b-J+1$. The jump bound puts the
hit at most $b$, since the start is below the right strip. Keep
the portion after the last preceding index below $a$, or start
at the original first vertex if there is no such index. In the
first case the entry is at most $a+J-1$ by the jump bound. In the
second case the original start already belongs to that strip.
The retained path stays in $[a,b]$. Reflection of the indices
gives the left-crossing argument. This proves factoriality, that
every factor of an accepted block is accepted.

A deterministic finite automaton scans a block from left to right.
It stores the length capped at $2J$, the letters of the first $J$
and current last $J$ columns, and the directed reachability relation
in the processed graph between valid vertices in these retained
columns. A column in both ranges is stored once. On appending a
column, add its valid vertices and the edges within it and in
both directions between it and the previous last $J$ columns.
The jump bound accounts for every new edge to the processed
prefix. Take the transitive closure with the stored relation and
restrict it to the new retained columns. The old relation already
accounts for paths through forgotten vertices. All stored data
range over finite sets. Accept short blocks by definition and test
the indicated reachability between the strips for longer blocks.

An infinite actual path that repeats a vertex yields a directed
cycle. A path without repetitions eventually leaves every finite
band of indices, since each band has finitely many vertices. Its
jumps are bounded, so it tends to one of the two infinities.
If it tends to $+\infty$, choose an occurrence of any bulk factor
of length at least $2J$ entirely to the right of both the initial
index and every exceptional site. Recurrence ensures such an
occurrence. Stop at the first index at or above its right strip
and discard the path through the last preceding index below the
occurrence. The same bounded-jump argument gives a right crossing
inside the occurrence. Short factors belong by definition. For
escape to $-\infty$ use left crossings.

Conversely, a directed cycle can be repeated. If every bulk factor
is right-crossable, fix a starting column beyond the exceptional
sites. Take blocks beginning there of arbitrarily large length
$m$. They give actual finite paths from a fixed finite set, and
erasing loops still leaves paths with length at least
$\lceil(m-2J+1)/J\rceil$ for $m\ge2J$. Finite branching and
König's lemma give an infinite actual path. For left crossings
fix the ending column in the clean left tail and use the last
$J$ columns there as the fixed finite starting set. $\square$

**Lemma 23.5 (Minimum-image crossing certificate).** Let $R$ be
one of the crossing languages of Proposition 23.4. If its complete
reachable deterministic finite automaton has only accepting states,
every bulk factor belongs to $R$. Otherwise merge its rejecting
states to a sink and write $Q$ for the resulting state set. For
a nonempty occurring bulk factor $u$ of length $h$, suppose
every $H+1$ consecutive indices contain the start of an occurrence
of $u$. Write $Qw$ for the image of the full state set under a word
$w$, and put $C=Qu$ and $L=2h+H$. A finite certificate that every
bulk factor belongs to $R$ is

$$
|C|\ge2,\qquad Cv=C
\quad\text{for each occurring factor }uv
\text{ with }|uv|\le L\text{ and }v\text{ ending in }u .
$$

If every bulk factor belongs to a proper $R$, a nonempty $u$ of
minimum $|Qu|$ gives this certificate with any valid gap bound $H$.
At any immortal residue $r_0\notin K$ for an anchored graph, that
graph is immortal throughout a relative neighbourhood in
$[0,\gamma]$.

**Proof.** Factoriality rules out every accepted extension of a
rejected word, so merging the rejecting states preserves the
language. For $w\notin R$, factoriality also gives $xw\notin R$
for every prefix $x$. All states are reachable, so $Qw$ is then
the singleton sink. The converse follows by applying $w$ to the
initial state.

From one occurrence of $u$, choose successive earliest disjoint
occurrences to its right and latest disjoint occurrences to its
left. Adjacent start indices are at distance at most $h+H$.
The span from the start of one occurrence through the end of the
next is $uv$ of length at most $L$ with $v$ ending in $u$.
Reading any finite sequence of these spans from a first $u$,
appending only the consecutive segments $v$, leaves the image
$C$. Every finite factor is contained in such a sequence. A
forbidden factor would send every state to the absorbing sink,
contradicting $|C|\ge2$ for the full span.

If all bulk factors belong to $R$, a nonempty factor minimizing
$|Qu|$ has $|C|\ge2$ because its image contains the sink and an
accepting state. For each occurring $uv$ as in the certificate,
the suffix $u$ gives $Cv=Quv\subseteq Qu$. Minimality gives
$|Cv|\ge|Qu|$, so $Cv=C$.

A directed cycle at $r_0\notin K$ uses finitely many actual tests
at fixed indices. Each tested affine expression in $r$ over $K$
is identically zero or has no zero at $r_0$. Thus every test,
including a comparison at equality, persists near $r_0$. In the
crossing case, a universal language needs no witness. For a proper
language use a minimum-image $u$ and its common witnessing arc from
Lemma 23.3 to get one gap bound $H$ near $r_0$. Shrink the
neighbourhood so all factors through $L=2h+H$ are unchanged.
The same image and return tests certify crossing there.
Proposition 23.4 gives an infinite actual path throughout that
neighbourhood, including at residues for which some orbit indices
hit cuts. $\square$

**Theorem 23.6 (Deciding immortality at rational rank at most three).**
For the systems of Definition 23.1, if a nonzero $K$-linear form
has discrete image on $\Gamma$, existence of an infinite legal
trajectory from an arbitrary real start is decidable. Every yes
instance has an immortal start in $K^2$. The projection hypothesis
holds exactly when $\rho\le3$, and it permits rank-three inputs
with both original coordinate projections dense.

**Proof.** An immortal real residue has an immortal graph for
some affine starting function by Lemmas 23.2 and 23.3. If the
residue is outside $K$, Lemma 23.5 gives a relative neighbourhood
of immortal residues for this graph, which contains a rational
residue. At an immortal residue in $K$, Lemma 23.2 gives a start
$(a(r),r+j\gamma)$ in $K^2$. Its inverse coordinate image also
belongs to $K^2$.

Enumerate $r\in K\cap[0,\gamma]$ by enumerating pairs of rational
coefficients in the basis $(1,\sqrt2)$ and testing the closed
interval bounds. For each such $r$ and each affine starting
function, interleave the following searches.

1. Search for actual cycles in growing finite bands $[-N,N]$.
   Build each induced graph using exact comparisons in $K$,
   including all weak guard comparisons at cut hits, and check
   for directed cycles, including self-loops. Every finite
   cycle is contained in some band.
2. Use the right and left crossing automata. If either language
   is universal, accept. Otherwise enumerate the nonempty
   bulk factors $u$ by length $h$. To enumerate the factors of
   a length $b$, sort the shifted cuts from Lemma 23.3 modulo
   one in $K$, and read the window at an interior sample point
   in $K$ of each cell. The increasing-phase convention at
   a cut gives the same factor as the following cell. Every
   cell's factor occurs by density.

   For each $u$, choose an open witnessing arc $I$ with endpoints
   in $K$ and closure inside a cell giving $u$. Find a finite
   cover of the circle by $I-j\beta$ for $0\le j\le H$, modulo
   one, by increasing $H$. Test coverage exactly at all endpoints
   and at an interior point of each intervening cell. The search
   terminates by density of the forward orbit and compactness.
   The cover gives the gap bound $H$. Enumerate all bulk factors
   through $L=2h+H$ by the same arrangements. For each proper
   crossing language apply the finite tests of Lemma 23.5 with
   $C=Qu$. Accept if the tests succeed in either direction.

A cycle or a crossing certificate proves survival by Proposition
23.4. If the actual graph is immortal, it has a cycle or its
bulk word has all factors in one crossing language. In the
latter case the universal test or a minimum-image factor ensures
acceptance. Thus the interleaved search accepts every yes instance.

In parallel, enumerate lengths $N$ and check all phase-compatible
words of length $N$ for feasibility from a real start in $S$.
For such a word, pull each effective guard back by the sum of
the preceding shifts. The intersection with $S$ is decided by
exact linear feasibility over the reals with coefficients in
$K$. Reject if every word at some length is infeasible. If
feasible words have arbitrarily large lengths, their prefix tree
is finitely branching and has an infinite branch. The feasible
starting sets for its successive prefixes are nested, nonempty
and closed in $S$. A point in their intersection realizes the
whole branch. Hence the negative search terminates exactly in
the mortal case, and one of the two searches always terminates.

For the rank criterion, if the $K$-span of the shifts has
dimension at most one, take a nonzero form annihilating that
span. Otherwise choose two shifts forming a $K$-basis and
pass to their coordinates. If $\rho=2$, every shift has rational
coordinates, and either coordinate projection has discrete
image by clearing denominators. For $\rho=3$, extend the two
shifts to a $\mathbb Q$-basis of the shift span by adding a
third shift with coordinates $a+\sqrt2\,b$, where
$a,b\in\mathbb Q^2$ and $b\ne0$. All irrational coefficient
vectors are rational multiples of $b$. A nonzero rational
linear form vanishing on $b$ sends the shifts into $\mathbb Q$,
with a common denominator. Composing with the basis change
gives the required $K$-linear form.

The shifts $(1,0)$, $(0,1)$ and $(\sqrt2,\sqrt2)$ have rank
three, both coordinate images contain $\mathbb Z+\sqrt2\,\mathbb Z$,
and the form $(x,y)\mapsto x-y$ has image $\mathbb Z$ on their
generated group. Scaling all three by $1/2$ preserves rank
and density and permits nonempty rectangular guards in the
unit square. For rank four the $\mathbb Q$-span is all of $K^2$.
A nonzero $K$-linear form is onto $K$, so the projected span
has $\mathbb Q$-dimension two. A discrete subgroup of $\mathbb R$
has $\mathbb Q$-span of dimension at most one. $\square$

**Proposition 23.7 (Physical value at a mean cap of zero).**
Consider the offline game of Definition 2.1 with primitive Alice
and finite complete Bob, allowing any finite number of Bob states.
Let $b(A)$ be the mean score and suppose
$b(F_e(A))\le b(A)$ for every edge and real input. Call a step
tight if equality holds. Then $V\le0$, and the following are
equivalent.

1. From some Alice phase and some real virtual score there is
   an infinite tight path.
2. The offline value from physical zero is zero for free Alice
   start and for every prescribed Alice start.

In the mortal case there are $N\ge1$ and $\delta>0$ such that
$V\le-\delta/N$ at every start. For matrices over $K$, the
loss bound $\delta$ is computable from $N$.

**Proof.** Use the endpoint recurrence of Definition 2.1, with
physical start $A=0$ and payoff $W(w)=\min_jF_w(0)_j$.
Set $B=\max_{e,i,j,k}|M_e(i,j)-M_e(i,k)|$. For output columns
$j,k$, comparison with a row minimizing column $k$ bounds
$F_e(A)_j-F_e(A)_k$ by $B$. Swapping the columns bounds its
absolute value. Each update is continuous, monotone and
equivariant under adding a common scalar. Thus the centered
dynamics preserve the compact set

$$
\mathcal D=\{A:b(A)=0,\ \max_i A_i-\min_i A_i\le B\},
$$

which contains zero and every centered output. Writing $\mathbf1$
for the all-ones vector and $d=\|A-A'\|_\infty$, apply $F_w$
to $A'-d\mathbf1\le A\le A'+d\mathbf1$ to obtain
$\|F_w(A)-F_w(A')\|_\infty\le d$.

Let $H_n$ be the maximum of $W(w)$ for length $n$ and free
Alice endpoints, and $H_n(p)$ the maximum with Alice prescribed
to start at $p$. The endpoint spread bound gives
$H_{n+m}\le H_n+H_m+B$ for $n,m\ge1$, since the score after
a prefix of length $n$ is coordinatewise at most
$(H_n+B)\mathbf1$. Subadditivity of $H_n+B$ and bounded
entries give a finite limit for $H_n/n$. By primitivity there
is a common connector length $q$ from $p$ to any phase.
If $C_0$ bounds the absolute costs, the score after that
connector is at least $-qC_0\mathbf1$, so
$H_{n+q}(p)\ge H_n-qC_0$. Together with $H_n(p)\le H_n$
this gives the same limit at each start. The terminal minimum
is at most the terminal mean, which is at most zero, giving
$V\le0$.

For an infinite virtual tight path, center its starting score
to $A^\ast$. All subsequent means are zero and all nonempty
prefixes have terminal minimum at least $-B$. From any prescribed
Alice start, follow a fixed connector to the starting phase
of this path, using the empty connector when already there.
Let $A^{\mathrm{phys}}$ be the physical score after the connector.
For every nonempty prefix $w$ of the virtual path, nonexpansiveness
gives

$$
\min_j F_w(A^{\mathrm{phys}})_j
\ge -B-\|A^{\mathrm{phys}}-A^\ast\|_\infty .
$$

These physical Alice words have a length-independent lower
bound on their offline payoff, giving $V=0$.

If no infinite tight path exists, there is a length $N$ at
which no legal word is tight from any score in $\mathcal D$
in any phase. Otherwise finite branching gives a word with
every prefix realizable tightly. Its tight initial sets for
successive prefixes are nested nonempty closed subsets of
$\mathcal D$, hence have a common point. At the resulting
finite obstruction length $N$, the loss
$L_w(A)=b(A)-b(F_w(A))$ of each legal length-$N$ word is
strictly positive on $\mathcal D$. The loss is continuous,
invariant under adding a common constant, and a sum of
nonnegative step losses. Its minimum over the finitely many
words and the compact score domain is a common $\delta>0$.
For matrices over $K$, compute it by fixing minimizing column
candidates in each step on finitely many closed polyhedral
pieces and minimizing the resulting affine losses over $K$.
Every length-$N$ block of a physical word starts with a
centered score in $\mathcal D$, including the block at zero.
The remaining steps have nonnegative loss. Thus

$$
W(w)\le b(F_w(0))\le-\lfloor |w|/N\rfloor\delta ,
\qquad V\le-\delta/N<0 .
$$

This proves the equivalence at every Alice start. $\square$

**Corollary 23.8 (Closed Q6.1 comparison with complete three-state
Bob).** Let the guards of Definition 23.1 be nonempty closed
rectangles in $[0,1]^2$ with shifted images still in the square.
Degenerate rectangles are allowed. There is an effective
realization with primitive Alice, complete three-state Bob
including loops, entries in $K$, and assignment bound
$\lambda=0$. If the input shifts have a discrete $K$-linear
projection, equivalently $\rho\le3$, there is an algorithm for
the physical comparison $V\ge0$. At every prescribed starting
Alice vertex and for free Alice start one has

$$
V\ge0\quad\Longleftrightarrow\quad V=0
\quad\Longleftrightarrow\quad
\text{the input system has an infinite trajectory from some real start}.
$$

**Proof.** Use the prior rectangular instance of the guarded
realization in §2 and §8. Give Alice one vertex per phase
and one edge per guarded shift, adding the auxiliary phases
and connectors below. For a guard
$R_e=[l_1,u_1]\times[l_2,u_2]$ and shift
$\eta_e=(\eta_1,\eta_2)$, put $\eta_0=0$ and
$a_j=\eta_j-(\eta_1+\eta_2)/3$. In the row-source,
column-target convention the payoff matrix is

$$
C_e=\begin{pmatrix}0&u_1&u_2\\ -l_1&0&1\\ -l_2&1&0\end{pmatrix},
\qquad M_e(i,j)=C_e(i,j)+a_j .
$$

The diagonal candidates give $F_e(A)_j\le A_j+a_j$ and
$\sum_j a_j=0$. Equality of means holds precisely when every
diagonal candidate minimizes its column. In the projective
coordinates $z_j=A_j-A_0$, comparison in columns $1,2$
with row $0$ gives $z_j\le u_j$, and comparison in column
$0$ with rows $1,2$ gives $z_j\ge l_j$. The remaining
comparisons give $|z_1-z_2|\le1$, already implied by the
rectangle. Thus the tight guard is exactly $R_e$ with
all ties included, and on it the projective update is
$z\mapsto z+\eta_e$.

In the prior zero-cap construction, two auxiliary Alice phases
have opposite edges, one with singleton guard $\{(0,0)\}$,
the other with singleton guard $\{(1,1)\}$, both with zero
shift. Add a connector with every matrix entry equal to $-1$
for each ordered pair of Alice vertices, including loops.
Alice is primitive. Each connector sends the input to its
minimum minus one in every column and loses at least one
unit of mean. An infinite tight path therefore uses only
guarded edges, and the auxiliary guards cannot be used
consecutively. The infinite tight paths are precisely the
input trajectories in projective coordinates.

For a guarded edge, choose a real score with projective
coordinates in its nonempty guard. Every permuted column
candidate is at least the diagonal candidate. Summing
cancels the input scores and shows every assignment sum
is nonnegative. The diagonal has sum zero, giving
$g(e)=0$ for the weights of Theorem 2.2. The connectors
have $g(e)=-1$, and the auxiliary two-cycle has mean zero,
so $\lambda=0$. The auxiliary shifts leave the group of
translations unchanged. Proposition 23.7 gives the
physical equivalence and the strict negative gap in the
mortal case. Theorem 23.6 decides which case holds. $\square$

For another mean-capped game with primitive Alice and complete
Bob, Proposition 23.7 and Theorem 23.6 give the same closed
comparison at zero whenever its entire projective tight-edge
relation on the invariant score domain is presented by a
guarded translation system satisfying Definition 23.1 and the
projection hypothesis. One may restrict to the invariant
domain since every virtual path enters it projectively after
one step.

**Sources and proof status.** Tom Meyerovitch and Aidan Young,
_Rationality and computability of the covering radius for sofic
shifts_, arXiv:2603.21449v1, supply the offline value in
equation (6) and pose Question 6.1. The guarded translation
decision and its use for this closed comparison are derived
in this volume. The diagonal realization uses §2 and §8. The
specific rectangular construction and auxiliary cap cycle
come from the project's prior `q61-exact-threshold-oracle.answer.txt`,
§§5–6 through formula (22). [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The ordinary proof is from `q61-discrete-linear-projection-closed-threshold.txt`
and was independently reviewed. The research record
`q61-discrete-linear-projection-codex-reviews.json` records the
architecture review of the effective-guard hypothesis and the
independent check of the crossing and minimum-image arguments.
The project antecedent `q61-closed-guard-immortality-pro-answer.txt`
gives a fixed-residue alternative via the decidable monadic
second-order theory of a two-sided mechanical word. The
algorithm above uses the finite certificates directly.
Lean kernel formalization of the finite-automaton step is
pending. The rank-four translation problem and general field
membership in Question 6.1 remain open here.

## 追加锚（本行以下为增补区）

## 24. Cycle displacement and finite history for the closed threshold

For the guarded translations of Definition 23.1, the discrete
projection test of Theorem 23.6 can be applied component by component
to the displacements of closed walks. Finite histories can further
reduce the displacement group that the test needs to consider.

**Theorem 24.1 (Discrete projection of cycle displacements).** Let
$K=\mathbb Q(\sqrt 2)$ and consider a compact guarded translation
system as in Definition 23.1, with an arbitrary real virtual start
in any phase. For each cyclic strongly connected component $C$ of
the phase graph, let $\Lambda_C$ be the subgroup of $K^2$ generated
over $\mathbb Z$ by the total displacements of all closed directed
walks in $C$. Suppose for each such $C$ there is a nonzero
$K$-linear form $\ell_C:K^2\to K$ for which $\ell_C(\Lambda_C)$
is discrete in $\mathbb R$. Then existence of an infinite legal
trajectory is decidable. The hypothesis is effectively testable
and holds exactly when every $\Lambda_C$ has $\mathbb Q$-rank at
most three.

**Proof.** An infinite walk in a finite phase graph eventually
stays in a single cyclic strongly connected component, since the
condensation graph is a finite directed acyclic graph. Dropping the
finite prefix gives an allowed virtual start. Conversely, any
infinite legal trajectory in a component is legal in the original
system. It therefore suffices to test the restrictions to the
cyclic components.

In one such component $C$, choose a root and a directed path from
the root to each phase $v$. Let $h_v$ be its displacement and take
the empty path at the root. In phase $v$, write $y=x-h_v$. An edge
$e:v\to w$ then has guard $G_e-h_v$ and displacement

$$
d'_e=d_e+h_v-h_w.
$$

The translated guards and images lie in the finitely many translates
$S-h_v$. Choose a common effectively bounded compact $K$-polyhedral
box containing them. Every step in the translated box enforces its
source guard and lands in the translated domain of its target
phase. Thus phasewise translation gives precisely the same legal
trajectories.

For each $w$, choose a directed return path to the root with
displacement $k_w$. The two displacements $h_v+d_e+k_w$ and
$h_w+k_w$ come from closed directed walks at the root, allowing
the empty walk of displacement zero. Their difference is $d'_e$,
so every $d'_e$ belongs to $\Lambda_C$. For any closed directed
walk the potential terms telescope, so its original displacement
is a sum of the new edge displacements, with edge multiplicities.
Consequently,

$$
\sum_{e\text{ internal to }C}\mathbb Z d'_e=\Lambda_C .
$$

Theorem 23.6 now applies to the translated component. The finite
list of $d'_e$ gives a rank computation over $\mathbb Q$ in the four
coordinates of $K^2$. In detail, if the $K$-span has dimension at
most one, take a nonzero form vanishing on it. Otherwise choose
two $K$-independent generators as a $K$-basis. At $\mathbb Q$-rank
at most three, these two vectors extend to a $\mathbb Q$-basis of
the span with at most one extra vector. In these coordinates the
vectors of $\sqrt 2$ coefficients therefore lie on at most one
rational line. A nonzero rational linear form annihilating that
line sends the finitely many generators to rationals with a common
denominator, giving a discrete image. At rank four the rational
span is all of $K^2$. Every nonzero $K$-linear form then has image
with rational span $K$, whereas a discrete subgroup of
$\mathbb R$ has rational rank at most one. $\square$

### 24.2. Finite history filters infeasible blocks

**Proposition 24.2 (Finite-history refinement).** For each integer
$m\ge1$, there is an effective refinement of Definition 23.1
with phases given by realizable length-$m$ edge histories. It
preserves existence of an infinite legal trajectory from some
real virtual start. The guards remain closed and polyhedral, and
for rectangular input they are closed rectangles or empty. If
every cyclic component at any one finite refinement satisfies
Theorem 24.1, existence in the original system is decidable on
this class, even when a sufficient $m$ is unspecified.

**Proof.** For each phase-compatible word $w=e_1\cdots e_m$, let
$S_w$ consist of the endpoints of its legal executions. A point
at the endpoint determines the point before each edge by
subtracting the remaining displacement. Hence

$$
S_w=\bigcap_{i=1}^m
\left(G_{e_i}+\sum_{j=i}^m d_{e_j}\right).
$$

Keep the words for which $S_w$ is nonempty, as decided by exact
real linear feasibility over $K$. Each $S_w$ is closed, compact,
and contained in $S$. From a word ending in phase $v$, an original
edge $e:v\to v'$ gives a refined edge to the length-$m$ suffix
of $we$, with guard $S_w\cap G_e$ and shift $d_e$. Discard an
empty guard. Every point in a nonempty guard extends an execution
of $w$, so its image lies in the suffix domain. All constraints are
weak, including at boundaries of degenerate rectangles.

An original infinite trajectory gives a refined one after its
first $m$ steps. Conversely, forgetting the history of a refined
trajectory gives an original legal trajectory. One can also
prepend a legal execution of the initial stored history ending
at the exact initial point, by the definition of $S_w$.

A closed walk in the refined phase graph can combine edges whose
continuous witnesses are incompatible at intermediate states.
The cycle group in Theorem 24.1 includes the displacements of
all graph closed walks, and its rank gives a sufficient test
for applying that theorem to the guarded dynamics. At each depth
the rank test terminates. With no specified depth, enumerate $m$
until every cyclic component passes and then run Theorem 24.1
on that refinement. $\square$

**Corollary 24.3 (Closed comparison in the original offline
game).** Let the input have the closed rectangular guards and
shifted images in $[0,1]^2$ of Corollary 23.8. If the original
phase graph or some finite-history refinement passes the cycle
displacement test, the comparison $V\ge0$ is decidable for
the original rectangular realization of §23, for free Alice
start and separately from every prescribed Alice start with
free endpoint.

**Proof.** Build the game from the original rectangular system as
in Corollary 23.8, with primitive Alice, complete three-state Bob
including loops, and assignment cap zero. Its tight guarded
edges give the original rectangular translations. The
always-lossy connectors and the auxiliary phases are exactly as
in that construction. Phase translation and history refinement
are used to decide the existence of a tight infinite virtual
trajectory. Proposition 23.7 gives the exact equivalence of that
existence with $V=0$, or equivalently $V\ge0$ under the zero cap.
For a prescribed Alice start, a fixed legal connector reaches
the virtual trajectory's phase and min-plus nonexpansiveness
bounds the difference between virtual and physical prefix scores
uniformly in length. Alice's endpoint is free. Bob minimizes
over entire legal walks after seeing Alice's walk, with both
Bob endpoints free as in Definition 2.1. $\square$

### 24.4. Rectangular examples with rank-four input

Set $c=1/4$, $\alpha=\sqrt2/8$, $Q=[0,c]^2$ and $t=c-\alpha$.
In phase $0$ use four loops $b_{ij}$ for $i,j\in\{0,1\}$ with
shifts $(\alpha-ic,\alpha-jc)$ and guards $I_i\times I_j$,
where $I_0=[0,t]$ and $I_1=[t,c]$. These implement addition of
$\alpha$ modulo $c$ in each coordinate, with both choices at
the closed wrap boundary. Their displacement group is

$$
L=c\mathbb Z^2+\alpha\mathbb Z(1,1).
$$

Indeed, $b_{00}$ gives the common irrational displacement and
its differences with $b_{10}$ and $b_{01}$ give the two rational
wrap generators. Thus $L$ has rational rank three and
$(x,y)\mapsto x-y$ sends it to $c\mathbb Z$.

First add an edge $0\to1$ with guard $Q$ and shift $(\alpha,0)$,
and an edge $1\to0$ with guard $Q+(\alpha,0)$ and the opposite
shift. Guards and images stay in $[0,1]^2$. The extra direction
makes the raw edge rank four. With $h_0=0$ and $h_1=(\alpha,0)$,
both cross-edge displacements become zero, and the cycle group
is $L$. Any point of $Q$ can continue by wraps, and either cross
edge can occur on an infinite legal trajectory. Corollary 24.3
decides the threshold and this example has $V=0$.

**Proposition 24.4 (A recurrent six-loop example).** A one-phase
system with six closed rectangular loops can have cycle rank four
while its length-one refinement has a single strongly connected
component with cycle group $L=c\mathbb Z^2+\alpha\mathbb Z(1,1)$
of rank three. A single infinite
legal trajectory uses every original loop infinitely often, and
the original rectangular game realizes $V=0$.

**Proof.** Keep the four loops on $Q$ in one phase, and put
$u=(1/2+\alpha,0)$. Add an outward loop with guard $Q$ and shift
$u$ and a return loop with guard $Q+u$ and shift $-u$. The two
squares are disjoint and contained in $[0,1]^2$. All six edges
are loops in the original phase graph. The irrational coefficient
vector of $u$ is proportional to $(1,0)$, independent of the
diagonal irrational coefficient vector of $L$. Thus the original
cycle group has rank four.

At length one, the phase storing the outward loop has endpoint
domain $Q+u$ and forces the return loop as the next edge.
Appending the return loop is possible only from the outward
phase. Every closed walk therefore appends the outward and
return loops equally often. Their displacements cancel, leaving
an element of $L$ on every refined closed walk.

The coordinate images of $I_0$ and $I_1$ under their respective
wrap shifts are $J_0=[\alpha,c]$ and $J_1=[0,\alpha]$. Each
$J_i$ meets $I_1$, and $J_1$ meets both $I_i$, since
$0<t<\alpha<c$. The phase storing $b_{11}$ therefore has a
self-loop and connects in both directions with every wrap phase.
Each wrap phase can append the outward loop, and the return
phase can append any wrap loop. All six phases are in one
strongly connected component. The $b_{11}$ self-loop gives
its wrap displacement. Subtracting that displacement from the
two-step closed walk through each other wrap phase gives the
other wrap displacements. This proves equality of the refined
cycle group with $L$.

For recurrence take a point with coordinates $x$ and $x+d$
modulo $c$, where $d=t/2$. During the diagonal rotation the
four wrap choices occur on the open intervals separated by
$0,t-d,t,c-d,c$ in the first coordinate. These intervals have
positive length and the rotation by $\alpha$ on the circle of
length $c$ is irrational, so the orbit visits all four
infinitely often. After every base step insert the outward and
return pair, which restores the base point exactly. The resulting
trajectory uses all six loops infinitely often. The refined rank
test applies, and Corollary 24.3 gives $V=0$ for free and
prescribed Alice starts. $\square$

### 24.5. Sources and open cases

Tom Meyerovitch and Aidan Young, _Rationality and computability
of the covering radius for sofic shifts_, arXiv:2603.21449v1,
define the offline value in equation (6) and ask for finite-time
exact computation and field membership in Question 6.1.
The cycle displacement and finite-history arguments here build
on the decision theorem and rectangular realization in §23.
[Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) ·
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The ordinary proof is from q61-cycle-displacement-projection.txt.
Independent Codex review in q61-cycle-displacement-projection-review.log
checked the integer group equality, the history construction,
the examples, and the transfer to the offline threshold. The
closed threshold for systems with a rank-four cycle group in
some cyclic component at every finite refinement remains open
for this approach. General field membership in Question 6.1
also remains open here.

## 追加锚（本行以下为增补区）

## 25. Lean formalization of the cycle subgroup identity

The directed subgroup equality in §24.1 is formalized for labeled
directed walks with weights in any additive commutative group.
Choose a walk from the root to each vertex and assume each vertex
has a return walk to the root. Shifting each edge weight by the
difference of its source and target offsets gives generators for
exactly the subgroup generated by the original closed-walk weights.
The offset of a vertex is the weight of its chosen outward walk.
[Lean theorem and Blueprint](https://github.com/the-omega-institute/trureturing/blob/11ffa419c7e446b2e0f55c96f5c51fbbe9814148/Blueprint/D5/S3/Combinatorics/Graph/LayeredCirculation/CycleDisplacement.md#directed-cycle-displacements)

The guarded-translation decision in Theorem 24.1, the finite-history
refinement in Proposition 24.2 and the transfer in Corollary 24.3 have
ordinary mathematical proofs. When some cyclic component retains
cycle rank four after every finite refinement, the closed threshold
remains open for this approach. Exact value computation and field
membership in general Q6.1 remain open.

## 追加锚（本行以下为增补区）

## 26. The Pell law for the diminishing clock

**本批导航。** Section 26 refines Theorem 22.1 with exact gain and period recovery in its clock construction. Section 27 uses the full-guard geometry of §17 and the first-clipping reduction of §16 to characterize stationary frequencies and physical equality for all rewards.

**Theorem 26.1 (Exact gain and recovery of the shortest accepting period).** Use the complete product-Bob construction of §22 on a finite primitive Alice graph with distinguished vertex $P$. Every mark ends at $P$ and has identical simulation matrix columns. Assume every simulation update weakly decreases the score mean and all simulation entries lie in $\mathbb Z[\sqrt2]$ with absolute conjugates bounded by an integer $D\ge1$. Assume there is a constant $C$ such that for every length there is an unmarked word from $P$ with simulation payoff at least $-C$ from zero. Use the two unmarked clock decorations and the clock mark of §22, with rational scale $0<\varepsilon<1/D$. A segment is a word from $P$ with exactly one mark, at the end. It is accepting if its simulation payoff from zero is zero. Write $n$ for the least accepting length if one exists.

Put $\theta=\sqrt2-1$ and define the Pell denominators by $Q_0=1$, $Q_1=2$, and $Q_{k+2}=2Q_{k+1}+Q_k$. For any segment of physical length $m\ge1$, including its mark, the maximum unscaled clock gain from the restored profile $(0,1,1)$ is

$$
q(m)=\min\bigl(\{1\}\cup\{\operatorname{dist}(j\theta,\mathbb Z):j\in\mathbb Z,\ 1\le j<m\}\bigr)
=\begin{cases}
1 & m=1,\\
\theta^{k+1} & Q_k<m\le Q_{k+1}.
\end{cases}
$$

The normalized finite-horizon offline maxima from physical zero converge, for free Alice starts and for each prescribed Alice vertex. Their limit is zero in the absence of an accepting segment and is $v_n=\varepsilon q(n)/n$ otherwise. A clock decoration of a shortest accepting segment gives an optimal period, and no shorter legal period attains a positive value $v_n$. For an accepting length $n$, the exact value gives

$$
\left|\operatorname{Norm}_{\mathbb Q(\sqrt2)/\mathbb Q}(V)\right|
=\frac{\varepsilon^2}{n^2},
\qquad
n=\frac{\varepsilon}{\sqrt{|\operatorname{Norm}(V)|}}.
$$

If $\varepsilon=a/b$ in lowest terms, the least common denominator of the rational coefficients of $V$ in the basis $(1,\sqrt2)$ is $bn/\gcd(a,n)$. In particular it is $bn$ at scale $1/b$.

With the promise that an accepting length, if present, is at most $N\ge1$, absolute error strictly below $\varepsilon/(4\sqrt2\,N^2(N+1))$ permits unique recovery by nearest value among $0,v_1,\ldots,v_N$. Uniform bounded-length recovery has sharp cubic precision scale $\varepsilon/N^3$. Adjacent values within a Pell plateau have gaps of order $\varepsilon/m^3$, while at the jumps $m=Q_{k+1}$ the quantity $m^2(v_m-v_{m+1})/\varepsilon$ tends to $1/2$. For each fixed rational $0<\varepsilon<1$, every length is realized by primitive Alice and complete three-state Bob games over one fixed finite quadratic payoff alphabet. In these realizations the accumulation set of $n^2 V/\varepsilon$ as $n\to\infty$ is

$$
\left[\frac1{2\sqrt2},\,\frac{1+\sqrt2}{2\sqrt2}\right].
$$

**Proof.** The clock calculation of §22 gives the distance minimum and attains it by choosing the half-open representatives $\{j\theta\}$ before the final mark. The length-one gain is measured from the restored profile. From physical zero a single preparing clock mark has payoff zero.

Let $P_0=0$, $P_1=1$ and give the $P_k$ the same recurrence as the $Q_k$. The initial conditions and $\theta^2+2\theta=1$ give

$$
Q_k\theta-P_k=(-1)^k\theta^{k+1},
\qquad
Q_kP_{k+1}-Q_{k+1}P_k=(-1)^k .
$$

For integers $0<j<Q_{k+1}$ and $h$, the determinant gives unique integers $u,v$ with $(j,h)=u(Q_k,P_k)+v(Q_{k+1},P_{k+1})$. The error is $\theta^{k+1}|u-\theta v|$. If $v>0$ then $u\le-1$, and if $v<0$ then $u\ge1$. Either gives $|u-\theta v|>1$. For $v=0$ the minimum is attained only at $u=1$. Thus the unique minimizing record on the plateau is $(Q_k,P_k)$, with the next record first available at $m=Q_{k+1}+1$.

After every mark the product scores return to the profile of §22 up to a scalar. A length-$m$ segment with negative simulation payoff has gain at most $-1/(Dm)+\varepsilon/m<0$ by the integral norm bound of §22. An accepting segment has best rate $\varepsilon q(m)/m$, strictly decreasing with $m$ because $q$ is positive and nonincreasing. The bounded first-mark and suffix estimates of §22 give the upper bound at every horizon. The preparation words give rate at least zero, and repeating a shortest accepting segment gives $v_n$ with bounded error from physical zero, including partial last copies. A fixed Alice connector transfers these lower bounds to each prescribed start. Any repeated period of positive optimal rate can be cut cyclically at its marks. Its rate is the length-weighted mean of its segment rates, so each segment must itself have length $n$ and attain $v_n$.

Every $q(n)$ is a unit of $\mathbb Z[\sqrt2]$, since $\operatorname{Norm}(\theta)=-1$. Its two integral coefficients are coprime. Scaling this unit by $a/(bn)$ gives the stated norm and denominator. In the compiler of §22 the scale $1/b$ is available uniformly with an integer $b>D$.

The formula $Q_k=((1+\sqrt2)^{k+1}-(-\theta)^{k+1})/(2\sqrt2)$ follows from the recurrence. The first and last values of $m q(m)$ on a plateau are $(Q_k+1)\theta^{k+1}$ and $Q_{k+1}\theta^{k+1}$, and the mesh is $\theta^{k+1}$. This proves the accumulation interval and gives $m q(m)>1/(2\sqrt2)$ for all $m$, including $m=1$. The adjacent gap is

$$
v_m-v_{m+1}
=\frac{\varepsilon q(m)}{m(m+1)}
+\frac{\varepsilon(q(m)-q(m+1))}{m+1}.
$$

The first term exceeds $\varepsilon/(2\sqrt2\,m^2(m+1))$ and is at most $\varepsilon/(m^2(m+1))$ by §22. At $m=Q_{k+1}$ the second term is $\varepsilon(1-\theta)\theta^{k+1}/(m+1)$, giving the quadratic jump limit. The gap to zero is $v_N>\varepsilon/(2\sqrt2\,N^2)$, so every candidate pair is separated by more than twice the stated tolerance. For large $N$, at least one adjacent pair starting at $N-2$ or $N-1$ lies within a plateau. Its midpoint is ambiguous at half its exact gap, of cubic order.

To realize these lengths, use an Alice $n$-cycle based at $P$ with only its last edge marked, a zero unmarked loop at $P$, and unmarked connectors of simulation cost $-1$ for all ordered vertex pairs. The cycle has simulation cost zero and the one-state simulation loses exactly the number of connectors. Thus the shortest accepting length is $n$, including the marked loop when $n=1$. The complete three-state clock and Alice connectors give common connecting length one. All weights come from the fixed scaled clock entries with shifts $0$ and $-1$. This realizes the ambiguous pairs over a common alphabet. For the literal inc–halt instance, the rank-one reset and scaling of §22 preserve the tight guard, successor and shortest length $19$. Since $Q_3=12$, $P_3=5$ and $Q_4=29$, its clocked physical value is $\varepsilon(17-12\sqrt2)/19$. $\square$

## 27. Full-guard occupation measures and the diagonal bound

**Theorem 27.1 (Exact displacement balance and physical equality for all rewards).** Let $W>0$ and let $S$ be a nonempty finite label set with real shifts $z_s\in[-W,W]$. Alice has one vertex with one unit-duration loop per label, and Bob has two states and all four edges with zero initial scores. For any real reward vector $t$, take the closed guards $[a_s,b_s]$ with $a_s=\max(0,-z_s)$ and $b_s=\min(W,W-z_s)$. The row-source payoff matrix is

$$
M_s=
\begin{pmatrix}
t_s+z_s/2 & t_s-z_s/2-a_s\\
t_s+z_s/2+b_s & t_s-z_s/2
\end{pmatrix}.
$$

Writing $y$ for first minus second score and $m$ for their mean, the update is $F_s(y)=\operatorname{clip}_{[0,W]}(y+z_s)$ with mean increment $t_s-|y+z_s-F_s(y)|/2$. The free-endpoint payoff is the final $m-y/2$. Denote the limiting normalized physical maximum by $V(t)$. An uncut stationary occupation is a probability measure on the closed state-label edges $(y,s)$ with $y\in[a_s,b_s]$, whose source $y$ and target $y+z_s$ marginals agree. Let $p_s$ be its label masses. The following are equivalent.

1. For every opposite-sign pair $z_i=A>0$, $z_j=-B<0$, one has $W\ge A+B$ if $A/B$ is irrational and $W\ge A+B-g$ otherwise, where $g$ is the positive generator of $A\mathbb Z+B\mathbb Z$ in the rational case.
2. The set of projected vectors $p$ is exactly $\{p\ge0:\sum_s p_s=1,\ \sum_s z_s p_s=0\}$.
3. For every reward vector $t$, the full physical value equals the static diagonal minimax bound

   $$
   U(t)=\min_{-1/2\le k\le1/2}\max_{s\in S}(t_s+kz_s).
   $$

**Proof.** The full-guard recurrence and pair width test are those of q61-full-guard-pair-proof.txt, §§1–3, with the calibration used in §17. The pair moves both add $A$ modulo $A+B$. An irrational orbit is dense, and a rational orbit has spacing $g$, which gives the respective necessary widths for a closed strip. The modular orbit from zero realizes both inclusive thresholds. In the physical game all Alice words concatenate, and the min-plus update is monotone and commutes with common translations. Thus the horizon maxima are superadditive, since after a prefix every score is at least its free-endpoint minimum. Bounded edge weights give the finite normalized limit.

Integrating the change of $y$ under stationarity gives the balance equation. An extreme vector of the balance polytope has at most two positive coordinates by perturbing in the common kernel of the normalization and moment rows on larger supports. The vertices are precisely the zero-shift unit masses and the normalized opposite-sign mixtures $(B,A)/(A+B)$. A zero label gives an identity orbit. Each compatible pair gives a stationary measure as a subsequential weak limit of the empirical state-label measures of its modular orbit from zero. The edge space is compact and the source and target integrals agree in the limit by telescoping. The label masses are forced by balance, and convex mixing realizes the polytope. Conversely, a measure projecting to a pair vertex uses only that pair. The source and target images of its compact support are both the common marginal support. From each point of that support one can therefore choose an outgoing edge in the support and continue indefinitely. The pair width test then applies. The empty polytope has no stationary occupation, and in the absence of opposite signs the only possible masses are on zero shifts.

The bound $V(t)\le U(t)$ follows by mixing Bob's two constant paths with probabilities $1/2+k$ and $1/2-k$. The finite slope calculation of the prior full-guard proof gives $U(t)$ as the largest of the pure rates $t_s-|z_s|/2$ and the opposite-pair averages $(Bt_i+At_j)/(A+B)$. The inequalities $t_s+kz_s\le U$ give upper and lower bounds on $k$. Pairwise consistency gives the pair averages, while consistency with $[-1/2,1/2]$ gives the pure rates. Each pure rate is achieved asymptotically by repetition from zero. Every compatible pair achieves its pair average by tight play from zero, since the displacement stays bounded and fixes the limiting proportions. The terminal correction is bounded by $W/2$.

If a pair fails the test, assign its two rewards zero and all others $-1$. Then $U=0$ by the two opposite slopes and $k=0$. By compactness and finite branching, some depth $L$ has no uncut word over the pair from any start in the strip, as in §4 of the prior full-guard proof. For each length-$L$ word over the entire alphabet, the negative total mean increment is continuous and nonnegative on the strip. It could vanish only for a wholly uncut word over the pair, so its minimum is positive. The minimum $\gamma$ over the finitely many words is positive as well. Consecutive blocks and a nonpositive remainder yield $V\le-\gamma/L<0$. $\square$

**Four signed rotation labels.** Take $0<h<W$ with $\alpha=h/W$ irrational, write $j=W-h$ and $\beta=j/W$, and use shifts $(h,-j,-h,j)$ for labels $(a,b,c,d)$. The pairs $(a,b)$ and $(c,d)$ are the forward and inverse rotations, and $(a,c)$ and $(b,d)$ have tight two-cycles. All pass the width test. The full physical formula specializes to the maximum of the four pure rates and the four pair rates

$$
\beta t_a+\alpha t_b,\qquad
\beta t_c+\alpha t_d,\qquad
(t_a+t_c)/2,\qquad
(t_b+t_d)/2 .
$$

At zero rewards $V=0$ and the tight edges are exactly the full closed guards. A positive mixture of the forward and inverse Lebesgue occupations has this entire optimal edge support and phase support $[0,W]$. A finite component-transition quotient would partition this phase support into cells on which enabled labels and their destination cells are constant. Choose a forward orbit avoiding $0,j,W$. Its unique forward label at every visited cell and the next cell would then be determined by that cell. The forward label sequence would be eventually periodic, contradicting its irrational wrap frequency $\alpha$. The full stationary label projection is given by the simplex and the single moment $hp_a-jp_b-hp_c+jp_d=0$.

**Exact strict gap at $W=3/4$.** Take only the labels $+$ and $-$, with shifts $\theta$ and $\theta-1$ and rewards zero. The irrational pair needs width $1$, and $U=0$. Apply the first-strict-clip reduction of §16 and q61-full-guard-pair-proof.txt, §4. The endpoint graph has the following edges, with costs given by overshoot before division by two.

$$
\begin{array}{c|c|c|c}
\text{start}&\text{end}&\text{word}&\text{overshoot}\\ \hline
0&0&-&1-\theta\\
0&W&++&2\theta-W\\
0&0&+-&1-2\theta\\
W&W&+&\theta\\
W&0&--&2-2\theta-W\\
W&W&-++&3\theta-1\\
W&0&-+-&2-3\theta-W
\end{array}
$$

Each listed word clips strictly for the first time at its last move. Finite uncut depth bounds the incomplete ends, and cycle decomposition gives the minimum mean overshoot over the four loops and two simple two-edge cycles. The cycle using $++$ and $--$ has mean overshoot $1/8$. Each loop has mean overshoot greater than $1/15$, using $2/5<\theta<5/12$. The remaining cycle has mean overshoot $(1/2-\theta)/5<1/50$. Its actual five-letter period $++-+-$ starts and returns at physical phase zero. Repeating it attains

$$
V=\frac{\theta-1/2}{10}=\frac{\sqrt2}{10}-\frac3{20}<U=0.
$$

## 28. Sources and verification scope

**文献表态。** Theorem 26.1 and the occupation and reward equivalences in Theorem 27.1 are repo-derived. Section 26 uses the product construction already published in §22 and q61-clock-pell-rate-proof.txt. Section 27 uses q61-full-guard-occupation-frequencies.txt and the full-support example in q61-bidirectional-rotation-exact-full-value.txt. The pair geometry, rate calculation and renewal reduction come from q61-full-guard-pair-proof.txt, with the prior full-guard calibration in §17 and renewal reduction in §16. Meyerovitch–Young supply the offline objective and Question 6.1. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [§17 publication](https://github.com/the-omega-institute/trureturing-source-theories/pull/62) · [§22 publication](https://github.com/the-omega-institute/trureturing-source-theories/pull/68)

**产地。** Codex prepared this append from the cited research proofs using the theory-volume-template and APPEND guidance. Independent SSHX reviews approved the Pell law, its realizations and approximate recovery in §26, and the full-guard equivalences and exact five-letter strict-gap example in §27. A follow-up SSHX audit confirmed the full-support obstruction to a finite component-transition quotient and the norm and least-denominator formulas under the clock scale hypothesis. Its comment identified a missing scale restriction in the companion research note. Theorem 26.1 includes $0<\varepsilon<1/D$, and the delivery check independently verified both arguments.

**核验边界。** A local guarded Lean kernel check passed for the complete three-state clock, including the physical preparing mark and the exact attained running-minimum optimum. The separate clock formalization PR #36262 merged into the main trureturing repository on 30 November 2026. The general halting reduction, the Pell closed form and recovery formulas, and the full-guard equivalences here are established by ordinary mathematical proofs. The nine-state value and shortest-segment Lean sources remain research drafts. The full-guard Lean draft addresses empirical displacement balance and the obstruction from bounded pair-only runs. General field membership in Question 6.1 remains open. [Canonical clock PR](https://github.com/the-omega-institute/trureturing/pull/36262)

## 追加锚（本行以下为增补区）

## 29. Sharp horizon bounds and a dominated physical reset

The finite game here is the one in equation (6) of Meyerovitch and Young. Alice walks in the finite primitive directed multigraph $H$ and Bob walks in $G$. Each move is an actual edge, with parallel edges and loops allowed. For Alice's entire length-$n$ walk $p$, let $W(p)$ be the minimum of $\sum_{i=1}^n P(q_i,p_i)$ over every legal length-$n$ Bob walk $q$. Both starts are free unless prescribed, and terminal vertices are always free. Let $H_n$ be the free-start maximum of $W(p)$ and put $H_0=0$. A common connecting length of a graph is a positive integer at which every ordered vertex pair admits a walk of exactly that length. [Graph conventions](https://arxiv.org/html/2603.21449v1#S2.SS2) · [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)

**Theorem 29.1 (Sharp two-sided finite-horizon certificate).** Let $a$ and $b$ be any common connecting lengths for Alice and Bob, respectively, and suppose the paired real payoffs satisfy $|P|\le C$. The limit $V=\lim_{N\to\infty}H_N/N$ exists. For every $n\ge1$,

$$
\frac{H_n-Ca}{n+a}\le V\le\frac{H_n+Cb}{n+b},
\qquad
nV-(C-V)b\le H_n\le nV+(C+V)a.
$$

With $d=\max(a,b)$, the interval in the first display has width at most $2Cd/(n+d)$. For each $n,a,b$ and $C>0$ that width bound is attained by a game with least connecting lengths $a,b$. Each of the two error inequalities is also attained, possibly by different games. If either or both starts are prescribed, the limiting value remains $V$. More precisely, write $F_n(s,t)$ for the horizon maximum with Alice's start $s$ and Bob's start $t$, and use $\ast$ for a free start. For $N\ge\max(a,b)$ and every choice of free or prescribed starts,

$$
NV-D\le F_N(s,t)\le NV+D,\qquad D=(C+V)a+(C-V)b.
$$

Proof. Every vertex has an outgoing edge by the connecting-length assumption. All the finite extrema exist, since every starting vertex allows a walk of each length. Fix $n\ge1$. For large $N$ write $N=kn+(k-1)a+r$ with $k\ge1$ and $0\le r<n+a$. Play $k$ copies of an Alice walk attaining $H_n$, join them with length-$a$ walks, and extend by $r$ moves. Every full Bob response restricts to a legal free-start response on every copy. The other moves pay at least $-C$ each, giving $H_N\ge kH_n-C((k-1)a+r)$. Thus $\liminf_N H_N/N\ge (H_n-Ca)/(n+a)$.

For the upper bound write $N=kn+(k-1)b+r$ with $0\le r<n+b$. Split any Alice walk into $k$ length-$n$ blocks separated by length-$b$ gaps, and a tail of length $r$. Bob selects a minimizing free-start reply to each actual block. Join the terminal vertex of each reply to the initial vertex of the next by a length-$b$ walk and extend the final reply through the tail. This legal response pays at most $kH_n+C((k-1)b+r)$, so $\limsup_N H_N/N\le (H_n+Cb)/(n+b)$.

Writing $h_n=H_n/n$, the enclosing interval has width

$$
\frac{a}{n+a}(C+h_n)+\frac{b}{n+b}(C-h_n)
\le \frac{2Cd}{n+d}.
$$

The two weights are nonnegative and sum to $2C$. The bound tends to zero, proving convergence. Multiplying the endpoints by their positive denominators gives the error inequalities.

For prescribed Alice start $s$, prefix a maximizing length-$n$ walk with an $a$-step connector from $s$. Restricting any Bob response to the suffix gives $F_{n+a}(s,\ast)\ge H_n-Ca$. Freeing Alice's start can only increase the maximum, and prescribing Bob's start can only increase the minimum. Conversely, for prescribed Bob start $t$, a minimizing reply to the actual length-$n$ suffix can be preceded by a $b$-step connector from $t$. Thus $F_{n+b}(s,t)\le H_n+Cb$ for either choice of Alice start. These bounds also hold at $n=0$ with zero empty-walk payoffs. Together they give $H_{N-a}-Ca\le F_N(s,t)\le H_{N-b}+Cb$ for all the stated start choices. Substitution of the error inequalities, which hold at $n=0$ since $|V|\le C$, gives the result.

For sharpness take a forward Alice chain $0\to1\to\cdots\to n$ whose edges pay $C$, with all other Alice edges paying $-C$, independently of Bob. For $a=1$ use the complete directed graph on the chain vertices with loops. For $a>1$ add a directed chain of $a-1$ new vertices, an edge from each original vertex to the first new vertex, an edge from the last new vertex to every original vertex, and a loop at every vertex. In the latter case original vertices can reach each other through the new chain in $a$ steps. From original to new or new to original the direct route takes at most $a-1$ steps. Between new vertices one can follow the chain forward, or wrap through one original vertex in at most $a$ steps. Loops pad every route to length $a$, and from $n$ back to $0$ exactly $a$ steps are needed. Give Bob a bidirected path of length $b$ with a loop at each vertex. Its end-to-end distance is $b$ and loops give common connecting length $b$.

For $a>1$, a completed excursion from one original vertex through new vertices to an original vertex uses at least $a$ negative edges. With $E$ such excursions a finite walk has at most $n(E+1)$ positive edges, since between excursions it can only advance along the forward chain or wait. Partial excursions at the endpoints contribute no positive edges. For $a=1$, count all negative edges as $E$, since every run of positive edges has length at most $n$. In either case, if a length-$N$ walk has $u$ positive edges, then $u\le n(E+1)$ and $N-u\ge aE$. Its limiting upper positive density is at most $n/(n+a)$, attained by repeating the entire forward chain with the length-$a$ return. Consequently $H_n=nC$ and $V=C(n-a)/(n+a)$, giving equality in the upper error inequality. Apply this construction with connector lengths $b,a$, then exchange the roles and negate the payoff. Because the original payoff depends on Alice alone, the new optimum at each horizon is exactly the negative of the original one. This gives $H_n=-nC$ and equality in the lower error inequality for the desired lengths $a,b$. The first example attains the width bound when $a\ge b$ and the second when $b\ge a$. Taking $n$ arbitrarily large with connector lengths fixed gives the sharp constant $2$ in $|H_n-nV|\le 2Cd$. $\square$

**Theorem 29.2 (Exact reduction by a dominated physical reset).** With the hypotheses of Theorem 29.1, fix any Alice vertex $s$, set $L=\max(a,b)$ and choose a rational $\rho<-C$. Adjoin one directed length-$L$ return from $s$ to itself, with private internal vertices and each added edge paying $\rho$ against every physical Bob edge. The augmented Alice graph is primitive. There is a length-preserving projection onto the old graph that fixes the old vertices and edges and sends the new return to a single fixed old return of length $L$. The augmented maximin equals the original at every finite horizon, with either or both starts free or prescribed at old vertices. The full new return sends each incoming Bob score vector $x$ to the constant vector with entry $\min_i x_i+L\rho$. For any closed Alice period of length $T$ containing $k>0$ private edges, its repeated-play rate is at most $V-k(-C-\rho)/T<V$. Rates of actual cycles consisting of an old return followed by the new return approach $V$.

Proof. If a graph has common connecting length $\ell$, it has every greater length by first taking an outgoing edge and then a connector. Choose an old length-$L$ walk $R$ from $s$ to $s$. For any augmented start and target, an internal start reaches $s$ in at most $L-1$ steps, and a target internal to the new return is reached from $s$ in at most $L-1$ steps. Use zero steps at old endpoints and fill the remaining time via the old graph. At total length $3L-2$ the old portion has length at least $L$, proving primitivity, including $L=1$ when the added edge is a loop.

Project the new return edge by edge and vertex by vertex onto $R$, identifying the two endpoint copies of $s$ with $s$. This preserves sources and targets even when $R$ repeats vertices or a horizon cuts the new return. It also fixes any prescribed old Alice start. Write $\delta=-C-\rho>0$ and $k(p)$ for the number of private edges in an augmented walk $p$. For every legal Bob response, the projected walk's payoff exceeds the original paired payoff by at least $\delta k(p)$. Bob's response set is identical for the two walks, including for any prescribed Bob start. Therefore the augmented minimum on $p$ is at most the old minimum on its projection minus $\delta k(p)$. Maximizing gives at most the old horizon value, and inclusion of all old Alice walks gives the reverse inequality. This applies to free-start walks beginning at a private vertex as well as those beginning at an old vertex.

On the full new return there is a legal length-$L$ Bob walk from every incoming vertex $i$ to every terminal vertex $j$. Each such walk costs exactly $L\rho$. Minimizing the incoming score plus this cost proves the stated reset formula, also for incoming scores in $\mathbb R\cup\{+\infty\}$ with at least one finite coordinate. Fixed Bob starts have just this form at time zero.

For a closed period $p$ with length $T$, the augmented offline minima on $p^m$ are superadditive in $m$, by restriction of a Bob response to its two parts. Bounded edge payoffs and Fekete's lemma give a normalized rate. If a prefix ends inside a copy, the partial copy changes the minimum by at most its length times $C'=\max(C,|\rho|)$. The lower bound follows by restriction and the upper by extending a minimizing Bob walk. A prescribed Bob start changes any free-start minimum at a length at least $b$ by between $0$ and $2bC'$ because the first $b$ moves of a minimizing response can be replaced by a connector to its vertex at time $b$. Applying the projection bound to $p^m$ gives at most $H_{mT}-mk(p)\delta$, hence the strict rate estimate.

For an old walk $w$ from $s$ to $s$, the cycle $w$ followed by the new return takes the all-zero Bob scores to the constant $W(w)+L\rho$. Every subsequent repetition adds exactly the same scalar, by translation invariance of the score update. Take an old length-$n$ maximizer and connect it before and after by length-$a$ walks to make such a $w$. Restricting any Bob response to the middle gives $W(w)\ge H_n-2aC$. The resulting cycle rate is at least $(H_n-2aC+L\rho)/(n+2a+L)$, which tends to $V$. The strict rate estimate supplies the upper bound, so the supremum of the physical reset-cycle rates is $V$ and is unattained among periods using private edges. $\square$

### 29.3. Infinite walks and exact-value scope

Starting at $s$, concatenate the cycles just constructed for $n=1,2,\ldots$. A complete block of length $n+2a+L$ pays at least $V(n+2a+L)-D_{\rm r}$ against every Bob response, where $D_{\rm r}=(C-V)b+2a(C+V)+L(V-\rho)$ by Theorem 29.1. By time $N$ there are at most $\sqrt{2N}$ complete blocks and the unfinished block has length $O(\sqrt N)$. Its per-edge cost is at least $-C'$. Thus every Bob response through time $N$ pays at least $NV-O(\sqrt N)$, and the horizon bound gives the matching asymptotic upper bound on the prefix minima. A single old connector from any prescribed Alice start preserves the limit. This walk resets infinitely often, with private-edge density tending to zero. Conversely, the projection inequality gives a free-Bob-start prefix minimum at most $H_N-\delta k(p_{[1,N]})$. The $2bC'$ estimate gives the same asymptotic upper bound for a prescribed Bob start. Hence positive upper density of private edges forces the lower limiting normalized minimum strictly below $V$.

For a fixed infinite Alice walk and either Bob start convention, let $u_N$ be the actual finite Bob minimum on its length-$N$ prefix. A single infinite Bob walk attains $\liminf_N u_N/N$ as its lower limiting average. Choose a subsequence $N_j$ along this lower limit with $N_j>N_{j-1}+b$ and $(N_{j-1}+b)/N_j\to0$. After fixing Bob's prefix through $N_{j-1}$, take a minimizing response at $N_j$, connect in $b$ moves to its vertex at time $N_{j-1}+b$, and follow its remaining edges. Start the construction at $N_0=0$ with the prescribed vertex or any free vertex. The cost at $N_j$ differs from $u_{N_j}$ by at most $2C'(N_{j-1}+b)$. Every prefix of the resulting infinite response costs at least its finite minimum, proving the equality.

Over $\mathbb Q(\sqrt2)$, all finite payoffs and the endpoints in Theorem 29.1 are computed by exact arithmetic and order in the field, yielding arbitrarily narrow certified intervals. In Theorem 29.2, one can compute a positive common connecting length in each graph, choose an integer upper bound $M\ge C$ for the finitely many absolute payoffs, take $\rho=-M-1$ and find $R$ by a finite walk search. The construction stays within the input domain of Question 6.1 and preserves the real value. Hence it preserves strict and weak comparisons to each threshold in $\mathbb Q(\sqrt2)$, equality, field membership and any exact-value output. Conversely, instances with these resets are themselves instances of Question 6.1. The paper asks both for a finite-time exact-value algorithm for every input and whether the value always belongs to $\mathbb Q(\sqrt2)$. These questions remain open here. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The finite-horizon bounds and reset reduction are ordinary proofs developed in q61-primitive-value-error-proof.txt and q61-dominated-reset-reduction-proof.txt. The graph conventions, offline objective and exact-value questions are from Meyerovitch and Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1. [Published source](https://arxiv.org/abs/2603.21449v1)

## 追加锚（本行以下为增补区）

## 30. Sharp pressure and critical Poisson approximation for the dominated reset

Use the physical game, base vertex and length-$L$ private return of Theorem 29.2. Write $q=\rho$ for the payoff on each private edge and $R$ for the fixed old return used by the projection $\pi$. For any legal Alice word $w$, write $F(w)=W(w)$ for the actual offline minimum over all legal Bob walks of the same length, with free endpoints. At positive horizon the edge word determines its endpoints, including when parallel edges occur. Let $J(w)$ be the number of occurrences of the final private edge. It is additive and counts complete traversals plus one if a nonempty initial fragment finishes the return.

### 30.1. Pressure comparison and attainment

**Theorem 30.1 (Sharp pressure comparison).** Define $d=F(R)-Lq\ge L(-C-q)>0$. For every real $\beta\ge0$ and $z>0$ set

$$
Z_{\rm old}(N,\beta)=\sum_{w\ {\rm old}} e^{\beta F(w)},\qquad
Z_{\rm new}(N,\beta,z)=\sum_{w\ {\rm augmented}} e^{\beta F(w)}z^{J(w)},
$$

where the sums include all length-$N$ legal Alice words. Both limits $P_{\rm old}$ and $P_{\rm new}$ of $N^{-1}\log Z_{\rm old}$ and $N^{-1}\log Z_{\rm new}$ exist. Write $t=z e^{-\beta d}$ and let $\lambda_L(t)>1$ be the unique solution of $\lambda^{L-1}(\lambda-1)=t$. Then

$$
0\le P_{\rm new}(\beta,z)-P_{\rm old}(\beta)\le \log\lambda_L(t).
$$

For every $L\ge1$ the upper bound is attained simultaneously for the stated $\beta,z$ by an old Alice graph with one loop and a Bob graph with one loop, with old payoff $m$ satisfying $|m|\le C$ and private payoff $q<-C$. In that instance $d=L(m-q)$ and the pressure difference is asymptotic to $ze^{-\beta d}$ as $\beta\to\infty$ for fixed $z>0$.

Proof. In either Alice graph take a common connecting length $a'$ and choose a connector for each ordered vertex pair. In the old graph use activity one. Appending the connector and a second word to a first word gives an injection at fixed input lengths $n,m\ge1$, since the two prescribed blocks recover the inputs. Every legal Bob reply restricts to legal replies on both blocks. Hence the output minimum is at least the sum of the input minima minus $C'a'$, with $C'=\max(C,|q|)$. The connector contributes activity at least $\min(1,z)^{a'}$. With $D=a'(\beta C'-\log\min(1,z))$ this gives $\log Z_{n+m+a'}\ge\log Z_n+\log Z_m-D$.

For fixed $n$, write any sufficiently large $N$ as $kn+(k-1)a'+r$ with $k\ge1$ and $0\le r<n+a'$. Iterate the bound and append a chosen legal $r$-edge continuation to each resulting word. Padding is injective and costs at most $r(\beta C'-\log\min(1,z))$ in the log weight. This gives $\liminf_N N^{-1}\log Z_N\ge(\log Z_n-D)/(n+a')$. The finite edge alphabet and bounded per-edge payoffs and activity bound $N^{-1}\log Z_N$ above and below. Take $n$ to infinity along a subsequence attaining the upper limit to obtain existence.

For $N\ge L$ write $j$ for the number of complete private traversals and $h$ for the number of remaining private edges, which lie in initial or terminal fragments. Bob has the same legal responses to $w$ and $\pi w$. For each such response $v$, write $S(w,v)$ for its paired sum. Restricting $v$ to each complete traversal and evaluating against $R$ gives

$$
S(\pi w,v)-S(w,v)\ge jd+h(-C-q).
$$

Indeed each block over $R$ pays at least its true free Bob minimum $F(R)$, each partial edge gains at least $-C-q$, and unchanged edges cancel. Taking the minima yields $F(w)\le F(\pi w)-jd-h(-C-q)$. Since $J(w)-j$ is zero or one and $\beta\ge0$, the ratio of the augmented weight to the weight of its projection is at most $\max(1,z)t^j$.

Given a projected length-$N$ word, choose the initial and terminal fragment lengths in $\{0,\ldots,L-1\}$ and the disjoint positions of the $j$ complete traversals. These choices determine the lift, because the private path is fixed in order and all remaining edges are unchanged. Overcount the placements by tilings of $N$ positions with unit old tiles and marked length-$L$ tiles, with weight $t$ per mark. The old and marked tiles are distinct even when $L=1$. The total weight $T_N(t)$ obeys $T_i(t)=1$ for $0\le i<L$ and $T_N(t)=T_{N-1}(t)+tT_{N-L}(t)$ for $N\ge L$. The function $\lambda^{L-1}(\lambda-1)$ increases strictly from zero to infinity for $\lambda\ge1$. The initial values satisfy $\lambda^{N-L+1}\le T_N(t)\le\lambda^N$, and the recurrence and the defining equation propagate both bounds. Inclusion of the old paths and summation over the lifts now give

$$
Z_{\rm old}(N,\beta)\le Z_{\rm new}(N,\beta,z)
\le L^2\max(1,z)T_N(t)Z_{\rm old}(N,\beta).
$$

Divide the logarithms by $N$ and pass to the limit. For the one-loop witness, $R$ is $L$ repetitions of the old loop, and both graphs admit any positive common connecting length. Give the old edge payoff $m$ against Bob's sole loop. Each tiling is now a legal walk from the base back to itself with weight $e^{\beta mN}t^j$. These walks supply $e^{\beta mN}T_N(t)$ as a lower bound for the augmented partition sum, while $Z_{\rm old}(N,\beta)=e^{\beta mN}$. Thus the pressure difference equals $\log\lambda_L(t)$. As $t\downarrow0$, $\lambda_L(t)\to1$ and $\lambda_L(t)-1=t/\lambda_L(t)^{L-1}\sim t$, so its logarithm is asymptotic to $t$. $\square$

In the augmented law proportional to $e^{\beta F(w)}$, for every $v>0$ and $\eta\ge0$,

$$
\limsup_{N\to\infty}\frac1N\log\Pr(J\ge\eta N)
\le -v\eta+\log\lambda_L(e^{v-\beta d}).
$$

Indeed the exponential moment of $J$ is $Z_{\rm new}(N,\beta,e^v)/Z_{\rm new}(N,\beta,1)$. Markov's inequality and $P_{\rm new}(\beta,1)\ge P_{\rm old}(\beta)$ give the bound.

### 30.2. The critical experiment on actual words and payoffs

**Theorem 30.2 (Uniform Poisson equivalence).** Keep the one-loop witness of Theorem 30.1 and fix $0\le U<\infty$. For integers $N\ge L$ with $N>U$, let $Q_{\tau,N}$ be the actual free-endpoint word law proportional to $e^{\beta_N(\tau)F(w)}$ for $0<\tau\le U$, with $\beta_N(\tau)=(\log N-\log\tau)/d$. At $\tau=0$ take the point mass on the all-old word. For both the whole-word and the payoff experiment there are Markov kernels in both directions to and from the observation $\operatorname{Pois}(\tau)$, independent of $\tau$. Each kernel has total variation error, uniformly over $0\le\tau\le U$, at most

$$
\frac{L(U^2+U)}{N}+B_{N,L,U},
\qquad
B_{N,L,U}=
\begin{cases}
0 & L=1,\\
L^2 e^U(U/N)^{1/L} & L\ge2 .
\end{cases}
$$

Both errors vanish at $\tau=0$. For each fixed $\tau$, the locations of complete traversals, scaled by $N$, converge in law to the Poisson point process of intensity $\tau$ on $[0,1]$.

Proof. A word from the base back to the base is a tiling. After removing the all-old factor $e^{\beta_N(\tau)mN}$, each length-$L$ tile has weight $\tau/N$. At zero intensity use weight one for the all-old word and zero for every other word. The number of tilings with $k$ marked tiles is $\binom{N-(L-1)k}{k}$ when $Lk\le N$, since shrinking each marked tile to length one leaves $N-(L-1)k$ tiles in all. The unnormalized count weights are $b_{N,k}=\binom{N-(L-1)k}{k}(\tau/N)^k$ on that range and zero outside it, with $b_{N,0}=1$. For all $k\ge0$,

$$
0\le \frac{\tau^k}{k!}-b_{N,k}\le \frac{Lk^2}{N}\frac{\tau^k}{k!}.
$$

For feasible $k$ the ratio of the two coefficients is the product of $1-((L-1)k+j)/N$ for $0\le j<k$, and the deficit of a product of factors in $[0,1]$ is bounded by the sum of their deficits. For infeasible $k$, $Lk^2/N\ge1$. This argument also applies at $\tau=0$ by multiplying the coefficient inequality by $\tau^k$, with the zeroth power set to one. The sum of the deficits is at most $e^\tau L(\tau^2+\tau)/N$. The Poisson law is a mixture of the normalized weights $b_{N,k}$ and the normalized nonnegative surplus, with surplus mass at most $L(\tau^2+\tau)/N$. In particular the count law conditional on both endpoints being the base is within this distance of $\operatorname{Pois}(\tau)$.

A word with at least one endpoint off the base has a nonempty initial or terminal fragment because $N\ge L$. Its weight relative to the all-old word is $(\tau/N)^k(\tau/N)^{h/L}$, where $k$ counts complete tiles and $h\ge1$ counts partial private edges. The at most $L^2$ choices of fragment lengths leave an intervening tiling whose total weight is at most $T_N(\tau/N)\le e^\tau$. The inequality in length follows by padding with old unit tiles. Since the all-old word supplies weight one, the probability of an off-base endpoint is at most $B_{N,L,U}$. When $L=1$ there are no private vertices.

The forward word kernel counts complete traversals. The reverse kernel sends a feasible count $k$ to the uniform distribution on base-to-base tilings with $k$ marked tiles, and sends an infeasible $k$ to the all-old word. On base-to-base words the actual conditional law given $k$ is exactly that uniform distribution. Apply contraction of total variation under these kernels and then the bound on the off-base probability. This proves the two errors for actual words. For payoffs, the reverse kernel follows the reverse word kernel by $w\mapsto F(w)$. The forward payoff kernel sends an observed value $mN-dk$ to $k$ for integers $0\le k\le\lfloor N/L\rfloor$, and any other value to zero. It agrees with the forward word kernel on the base-to-base part. The same bounds follow, and at zero intensity each of the four kernels gives the stated point mass. The payoff is also exactly sufficient for the word law: given an attained payoff, sample uniformly from its fibre, which is independent of the intensity. At $\tau=0$ the top fibre consists of the single all-old word because $q<m$.

Given $k$ base-to-base tiles, their starts are uniform over ordered separated placements in $\{1,\ldots,N-L+1\}$. Drawing $k$ independent uniform sites in $\{1,\ldots,N\}$, sorting, and conditioning on no excluded end site and all spacings at least $L$ gives this placement law. For each fixed $k$ the discarded probability is $O(Lk^2/N)$ by the union bound over sites and pairs. The scaled independent sites converge to independent uniform points on $[0,1]$. Combining fixed-$k$ convergence with the count approximation, the Poisson tail bound and the vanishing off-base probability proves the point process limit. $\square$

### 30.3. Sharp reverse deficiency from the two endpoints

**Theorem 30.3 (Sharp two-label reverse deficiency exponent).** Fix $L\ge2$ in the one-loop witness and any fixed $\tau>0$. Consider the labels $0,\tau$. For either the actual word experiment or its payoff experiment, let $\delta_N$ be the infimum over common reverse kernels from the Poisson count of the maximum, over these two labels, of the total variation error. Then

$$
\liminf_{N\to\infty} N^{1/L}\delta_N\ \ge\ e^{-\tau}\tau^{1/L}.
$$

The uniform reverse estimate in Theorem 30.2 gives $\delta_N=O(N^{-1/L})$ on the same labels.

Proof. For $N\ge 2(L-1)$ and $N>\tau$, write $u=(\tau/N)^{1/L}$. Let $A_N$ be the full word partition sum after removing the all-old payoff factor at activity one. Every word hits the base, and its first and last visits determine its fragment lengths $r,s\in\{0,\ldots,L-1\}$. The initial fragment is the unique $r$-edge suffix of the private return, and the terminal fragment the unique $s$-edge prefix. Given $r,s$, every tiling of the remaining $N-r-s$ positions occurs exactly once, including an empty middle when $N=r+s$. Thus

$$
\begin{aligned}
A_N
&=\sum_{r=0}^{L-1}\sum_{s=0}^{L-1}u^{r+s}T_{N-r-s}(\tau/N)\\
&=T_N(\tau/N)+2u T_{N-1}(\tau/N)+O_{L,U}(u^2)
\end{aligned}
$$

for $\tau\le U$ fixed or varying in a bounded interval. The remainder is nonnegative and bounded by $L^2e^Uu^2$ for $N>U$, since $T_{N-r-s}\le T_N\le e^\tau$. The two linear terms come from $(r,s)=(1,0)$ and $(0,1)$. The coefficient estimate gives $T_N(\tau/N)=e^\tau+O_{L,U}(1/N)$. At length $N-1$ use effective intensity $\tau(N-1)/N$ to obtain $T_{N-1}(\tau/N)=e^\tau+O_{L,U}(1/N)$. At fixed $\tau>0$, $N^{-1}=o(u)$ for $L\ge2$, giving $A_N=e^\tau(1+2u+o(u))$.

The zero-label law is a point mass on the all-old word. Its distance from the positive-label law is $1-A_N^{-1}$. This also holds for the payoff law, since the sole word of payoff $mN$ is the all-old word. For the Poisson laws the corresponding distance is $1-e^{-\tau}$. Subtracting the latter distance from the former gives

$$
2e^{-\tau}\tau^{1/L}N^{-1/L}+o(N^{-1/L}).
$$

A common reverse kernel contracts the Poisson pairwise distance, and the triangle inequality bounds the actual pairwise distance by this Poisson distance plus twice the maximum error. Taking the infimum over the kernels and the lower limit proves the estimate. $\square$

### 30.4. Sources and verification scope

The ordinary proofs are from the authored research note q61-dominated-reset-pressure-proof.txt and use the physical graph projection of Theorem 29.2. Meyerovitch and Young supply the original offline objective. The earlier Q6.1 note q61-synchronizing-renewal-fluctuations.txt supplies pressure under synchronization, a length-one reset perturbation bound and a fixed-temperature Gaussian law in its own setting. The canonical CategoricalProductPoisson result supplies a Poisson approximation for independent categorical trials, including the independent Bernoulli count case relevant to $L=1$. The free endpoints, length-$L$ tilings and the critical experiment studied here use the proofs above. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [CategoricalProductPoisson](https://github.com/the-omega-institute/trureturing/blob/aa5eb5a4883f168d4b004f05133dd494d55ef369/Blueprint/D5/S3/Estimation/TimeArrow/CategoricalProductPoisson.md)

The pressure and Poisson approximation proofs passed an independent analytic review. A separate independent review for this appendix verified the exact two-ended expansion, the fixed positive label against zero and the reverse lower bound for both actual observations. Exact finite checks comprised 216 full partition comparisons, 78 sharp tiling identities, 6,468 Poisson count coefficient deficits, 144 boundary weights and 609 first boundary expansions. The endpoint review also compared 880 exact partition polynomials with a direct graph recursion. Theorems 30.1–30.3 are ordinary proofs. Canonical Lean coverage and the general Q6.1 exact-value and field membership questions remain open.

## 追加锚（本行以下为增补区）

## 31. Endpoint-augmented Poisson approximation and exact two-label deficiencies

Use the pressure-attaining physical game of Theorem 30.1. Alice has one old loop at the base and a directed private return of length $L$ with $L-1$ private internal vertices. Bob has one loop. Write $a,b$ for the old and private edge payoffs, respectively, so $a>b$ and the deficit in §30 is $d=L(a-b)$. Alice's and Bob's endpoints are free. For an Alice word $w$ of length $N$ with $P(w)$ private edges, the literal offline payoff is $F(w)=aN-(a-b)P(w)$.

Throughout this appendix fix $L\ge1$ and $0\le U<\infty$. Take integer $N\ge\max\{L,2(L-1)\}$ with $N>U$. At intensity $0<\tau\le U$ use $\beta=(\log N-\log\tau)/d$ at activity one as in Theorem 30.2. Write $t=\tau/N$, $u=t^{1/L}$ and $h=\sum_{j=0}^{L-1}u^j$. After removal of the all-old factor $e^{\beta aN}$ the weight of $w$ is $u^{P(w)}$. At $\tau=0$ use $u=0$ and $0^0=1$, giving the point mass on the all-old word $w_0$. Denote the word and payoff experiments by $\mathcal W_N$ and $\mathcal F_N$.

### 31.1. The endpoint and count statistics

**Proposition 31.1 (Free-endpoint partition and payoff reconstruction).** Every word has a unique triple $(r,s,k)$ consisting of the initial and terminal private fragment lengths and the number of complete private returns. Its private length is $P(w)=r+s+Lk$. For $r,s\in\{0,\ldots,L-1\}$, $k\ge0$ integer and $m=r+s$, the unnormalized triple weight is

$$
A(r,s,k)=u^m\binom{N-m-(L-1)k}{k}(\tau/N)^k \quad\text{if }m+Lk\le N,
$$

and is zero otherwise. With $T_n(t)$ the base-to-base tiling partition of §30, the word partition is

$$
Z=\sum_{r,s,k}A(r,s,k)=\sum_{r,s}u^{r+s}T_{N-r-s}(\tau/N).
$$

The word conditional on any triple of positive probability is uniform on its fibre. A common kernel exactly reconstructs the word law from the observed payoff by sampling uniformly from its fibre. For $L\ge2$ the payoff at private length $L$ is shared by distinct feasible triples, so the triple of the original word is not determined by the payoff.

Proof. Every word hits the base since a private vertex leads to it within at most $L-1$ edges. The first base visit fixes the initial fragment, the unique $r$-edge suffix of the private return. The last visit fixes the terminal fragment, the unique $s$-edge prefix. Between those visits each outgoing old edge is a unit tile and each outgoing private edge forces a full length-$L$ tile. This gives a bijection with the tilings between the two specified fragments, including an empty middle. At $L=1$ the old and private loops are distinct edges and both fragment lengths are zero. Each edge word determines its endpoints, including in this parallel-loop case.

Shrinking each complete private tile to one marked tile leaves $N-m-(L-1)k$ tiles, so the binomial coefficient counts exactly the feasible middle arrangements. Each of those words has weight $u^m t^k$. Summing proves the partition formula and the conditional uniformity. The payoff determines $P(w)$, and each attained payoff fibre consists of words of equal weight at every label. The uniform kernel is common to all labels, including labels where some attained fibres have zero probability. The length-zero fibre is $\{w_0\}$. The deterministic word-to-payoff map and this kernel give exact equivalence of the word and payoff experiments. For $L\ge2$ the triples $(L-1,1,0)$ and $(0,0,1)$ are both feasible and give private length $L$. Sampling the word from its payoff fibre and then parsing recovers the triple law, including its joint law with the payoff. $\square$

### 31.2. Common kernels to the augmented experiment

**Theorem 31.2 (Uniform endpoint-augmented Poisson comparison).** Define the reference experiment $\mathcal A_N$ by the observation $(R,S,K)$, where $K\sim\operatorname{Pois}(\tau)$ and $R,S$ are independent of one another and of $K$. Each of $R,S$ has mass $u^j/h$ at $j=0,\ldots,L-1$. Set $M=R+S$ and

$$
C_L(\tau)=(L-1)(\tau^2+\tau)+\tau^2/2.
$$

For each of $\mathcal W_N,\mathcal F_N$ there are common Markov kernels in both directions to and from $\mathcal A_N$. Each kernel has total variation error at label $\tau$ at most

$$
\frac{\tau\,\mathbb E M+C_L(\tau)}{N}
\le \frac{2(L-1)U+C_L(U)}{N}.
$$

All four kernels are exact at $\tau=0$. Total variation is the supremum over events, or half the $\ell^1$ distance for these countable observations.

Proof. The unnormalized reference triple weight is $B(r,s,k)=u^m\tau^k/k!$ with normalizer $Z_\ast=e^\tau h^2$. Define the coefficient ratio $D_N(m,k)=k!\binom{N-m-(L-1)k}{k}/N^k$ when $m+Lk\le N$ and zero otherwise. Then $A=BD_N$ even at zero intensity. Define

$$
a_m(k)=\sum_{j=0}^{k-1}(m+(L-1)k+j)=mk+(L-1)k^2+k(k-1)/2.
$$

For feasible $k$, $D_N(m,k)$ is the product of the factors $1-(m+(L-1)k+j)/N$ for $0\le j<k$, all in $[0,1]$. Its deficit is at most the sum of the factor deficits. For infeasible $k$ we have $k\ge1$ since $N\ge m$. The final summand divided by $N$ is $(m+Lk-1)/N\ge1$ by integrality. Thus for all $k$,

$$
0\le1-D_N(m,k)\le a_m(k)/N.
$$

In particular $A\le B$. Taking expectations under the reference law and using the Poisson first and second moments gives

$$
0\le 1-Z/Z_\ast=\mathbb E[1-D_N(M,K)]
\le \mathbb E[a_M(K)]/N=(\tau\,\mathbb E M+C_L(\tau))/N.
$$

The law $B/Z_\ast$ is a mixture of $A/Z$ with weight $Z/Z_\ast$ and the normalized surplus $B-A$ with weight $1-Z/Z_\ast$. If the latter weight is zero the laws coincide. Their total variation distance is therefore at most $1-Z/Z_\ast$.

From the word to the reference use the deterministic parse in Proposition 31.1. From the reference to the word sample uniformly over the feasible triple fibre and send every infeasible triple to $w_0$. Applied to $A/Z$ the reverse kernel gives the exact word law, so total variation contraction gives the same bound in reverse. For the payoff, use the uniform payoff-fibre reconstruction followed by the parse in the forward direction and the reference-to-word kernel followed by $F$ in the reverse direction. These kernels depend on the fixed graph and horizon and are common to all intensities. At zero the actual and reference triple are both $(0,0,0)$, with word $w_0$ and payoff $aN$. Finally $\mathbb E M\le2(L-1)$ and $C_L$ increases on $[0,\infty)$, giving the uniform bound. $\square$

### 31.3. Two-label directional deficiency

**Lemma 31.3 (Exact deficiency for point-mass nulls).** Consider two experiments on labels $\{0,\tau\}$ with null laws $\delta_{x_0},\delta_{y_0}$, respectively, where the singletons are measurable. Let $p$ be the source alternative mass of $x_0$ and $q$ the target alternative mass of $y_0$. Directional deficiency, the infimum over common Markov kernels of the maximum of the two total variation errors, equals

$$
\delta(\mathrm{source},\mathrm{target})=\frac{(p-q)_+}{1+p}.
$$

Proof. For a kernel with maximum error $\varepsilon$, let $\alpha$ be the probability of an output off $y_0$ starting from $x_0$. The null label gives $\alpha\le\varepsilon$. The alternative output has mass at least $p(1-\alpha)$ at $y_0$, so $q+\varepsilon\ge p(1-\alpha)\ge p(1-\varepsilon)$. This proves the lower bound.

For $q=1$ the constant output $y_0$ is exact. Otherwise let $H$ be the conditional alternative target law off $y_0$. For $p\le q<1$, send $x_0$ to $y_0$ and send any other input to $y_0$ with probability $(q-p)/(1-p)$ and to $H$ with the remaining probability. The alternative output is exactly $q\delta_{y_0}+(1-q)H$. For $p>q$, put $\alpha=(p-q)/(1+p)$. From $x_0$ sample $H$ with probability $\alpha$ and output $y_0$ otherwise. From any other input sample $H$. The alternative output mass at $y_0$ is $p(1-\alpha)=q+\alpha$, with the same conditional law $H$ off $y_0$ as the target. The two errors both equal $\alpha$. These cases include $p=0$ and $p=1$, and swapping the experiments gives $(q-p)_+/(1+q)$ in reverse. The kernels are common to the two labels and can use the selected pair of laws. $\square$

### 31.4. First-order expansion of the partition

**Lemma 31.4 (Uniform partition deficit with infeasible counts).** For every integer $0\le m\le2(L-1)$ and $0\le\tau\le U$,

$$
\begin{aligned}
T_{N-m}(\tau/N)/e^\tau
&=1-\frac{m\tau+C_L(\tau)}{N}+E_N(m,\tau),\\
0\le E_N(m,\tau)
&\le\frac{(L+m)^2}{2N^2}(\tau^4+6\tau^3+7\tau^2+\tau).
\end{aligned}
$$

Consequently

$$
Z/Z_\ast=1-\frac{\tau\,\mathbb E M+C_L(\tau)}{N}+O_{L,U}(N^{-2}),
\qquad
\mathbb E M=\frac{2}{h}\sum_{j=0}^{L-1}j u^j\le L(L-1)u.
$$

Proof. For feasible $k$ put $x_j=(m+(L-1)k+j)/N$ for $0\le j<k$. The deficit $1-D_N(m,k)$ is the union probability for independent events of probabilities $x_j$. The union and first Bonferroni bounds give

$$
0\le \sum_j x_j-[1-D_N(m,k)]\le\sum_{i<j}x_i x_j\le\frac12\left(\sum_j x_j\right)^2.
$$

For infeasible $k$, $D_N(m,k)=0$ and $a_m(k)/N\ge1$ by the last summand bound in Theorem 31.2. For any real $x\ge1$, $0\le x-1\le x^2/2$. Hence in both cases

$$
0\le a_m(k)/N-[1-D_N(m,k)]\le a_m(k)^2/(2N^2).
$$

For $K\sim\operatorname{Pois}(\tau)$ the expectation of $D_N(m,K)$ is $T_{N-m}(\tau/N)/e^\tau$. The bound $a_m(k)\le(L+m)k^2$ holds for all $k\ge0$ integer, and the fourth Poisson moment is $\tau^4+6\tau^3+7\tau^2+\tau$. Taking expectations proves the expansion with its remainder on the entire count space. Averaging over $M$ in the reference law gives the formula for $Z/Z_\ast$. Since $0\le u\le1$ and $h\ge1$, the sum for $\mathbb E M$ is at most $2u\sum_{j=0}^{L-1}j=L(L-1)u$. The endpoint-length contribution to the first deficit coefficient tends uniformly to zero on $[0,U]$ and vanishes identically for $L=1$. $\square$

### 31.5. Sharp leading constants and their directions

**Theorem 31.5 (Sharp ordinary and augmented Poisson deficiencies).** Fix $\tau>0$ and restrict to labels $\{0,\tau\}$. Write $\mathcal E_N$ for either $\mathcal W_N$ or $\mathcal F_N$, and let $\mathcal P$ be ordinary Poisson observation. For $\mathcal E_N,\mathcal A_N,\mathcal P$ the positive-label masses of their respective null atoms are $q_N=1/Z$, $p_N=1/Z_\ast$, $p_0=e^{-\tau}$. The two directional deficiencies between any pair are as in Lemma 31.3 with the corresponding masses. For $L\ge2$, $\delta(\mathcal E_N,\mathcal P)=0$ for all sufficiently large $N$ and

$$
\lim_{N\to\infty}N^{1/L}\delta(\mathcal P,\mathcal E_N)
=\frac{2e^{-\tau}\tau^{1/L}}{1+e^{-\tau}}.
$$

For every $L\ge1$, $\delta(\mathcal A_N,\mathcal E_N)=0$ for every admissible $N$ on these two labels, and

$$
\lim_{N\to\infty} N\delta(\mathcal E_N,\mathcal A_N)
=\frac{e^{-\tau}[(L-1)(\tau^2+\tau)+\tau^2/2]}{1+e^{-\tau}}.
$$

For $L=1$, $\mathcal A_N$ and $\mathcal P$ are exactly equivalent and the latter limit applies to $\delta(\mathcal E_N,\mathcal P)$. On $[0,U]$ for fixed $U>0$, the actual-to-augmented direction and the maximum of the two augmented directional deficiencies have order $\Theta_{L,U}(1/N)$.

Proof. The all-old word is the unique word of payoff $aN$ and has weight one, so the two actual null-atom masses coincide. The reference origin has weight one and the ordinary Poisson count zero has mass $e^{-\tau}$. For $L\ge2$, $h^2=1+2u+O_L(u^2)$ and $N^{-1}=o(u)$ at fixed positive $\tau$. Lemma 31.4 gives $Z=e^\tau(1+2u+o(u))$. Therefore $p_0>q_N$ eventually and $p_0-q_N=2e^{-\tau}u+o(u)$. Lemma 31.3 gives $(p_0-q_N)/(1+p_0)$ in the Poisson-to-actual direction and zero in reverse. This gives the stated constant, refining the lower bound in Theorem 30.3.

The inequality $A\le B$ gives $p_N\le q_N$ at every admissible horizon. Lemma 31.3 gives $(q_N-p_N)/(1+q_N)$ from actual to augmented and zero in reverse. With $D=1-Z/Z_\ast$, we have $q_N-p_N=p_N D/(1-D)$. Lemma 31.4 gives $ND\to C_L(\tau)$ and both masses tend to $e^{-\tau}$, which proves the augmented limit. For $L=1$, both endpoint counts are zero, $Z=(1+\tau/N)^N$, and the constant in the actual-to-Poisson direction is $e^{-\tau}\tau^2/[2(1+e^{-\tau})]$. On the singleton label $\{0\}$, including when $U=0$, all experiments have zero deficiency in either direction.

On $[0,U]$ restriction to any fixed pair $\{0,\tau\}$ with $0<\tau\le U$ can only decrease deficiency. The augmented two-label limit is strictly positive. Theorem 31.2 supplies the matching order of the upper bound in both directions on $[0,U]$. $\square$

### 31.6. Sources and verification scope

The ordinary proofs use the reviewed research note q61-endpoint-augmented-poisson-proof.txt and the same physical game, point-mass zero label and literal payoff as §30. Meyerovitch and Young supply the offline objective and the general exact-value and field-membership questions. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The reviewed note records exact comparisons of the complete endpoint and private-length coefficient arrays in 48 graph cases, 60-digit transfer recurrences with all fragment totals along 15 parameter and horizon choices, and exact rational optimization of the two-label kernel on an 81-pair grid including degenerate masses. The dispatcher independently checked 209 graph enumerations, 58,768 coefficient bounds and 841 rational atom-kernel cases. The limits in Theorem 31.5 give the sharp constants on the selected two labels. The full-interval minimax constant and the general Q6.1 exact-value and field-membership questions remain open.

## 追加锚（本行以下为增补区）

## 32. Common kernels and sharp whole-interval Poisson deficiency

Use the physical game of §30 and the exact observations of Proposition 31.1. Alice has an old base loop and a directed private return of length $L\ge1$, and Bob has one loop. The old and private per-edge payoffs are $a>b$. For $N\ge\max\{L,2(L-1)\}$ and $N>U$, the word of private length $P$ has payoff $aN-(a-b)P$ and weight $u^P$ after removing the all-old factor, where $u=(\tau/N)^{1/L}$ at intensity $\tau\in[0,U]$. Use $0^0=1$ so the zero label is the all-old atom. Write $x=(r,s,k)$ for the two endpoint fragment lengths and the complete return count, $m(x)=r+s$, and $X=\{0,\dots,L-1\}^2\times\mathbb Z_{\ge0}$. Then $P=m+Lk$. With $p_\tau(k)=e^{-\tau}\tau^k/k!$ and $h=\sum_{j=0}^{L-1}u^j$, the reference and physical laws on $X$ are

$$
\pi_{N,\tau}(x)=u^m p_\tau(k)/h^2,\qquad
\mu_{N,\tau}(x)=\pi_{N,\tau}(x)D_N(m,k)/\mathbb E_\pi D_N,
$$

where $D_N=k!\binom{N-m-(L-1)k}{k}/N^k$ if $m+Lk\le N$, and zero otherwise. The reference is the product of two endpoint laws $j\mapsto u^j/h$ and the Poisson count. Parsing and uniform triple-fibre sampling give exact equivalence of the triple and word laws. Uniform sampling from the attained payoff fibre recovers the word law, since the payoff identifies the private length and every word of that length has the same weight. These common kernels include the zero label and $L=1$, when the two loops are distinct edges.

For a label set $J$, write $\delta_N(J)$ for the directional deficiency from the physical experiment to the augmented reference. It is the infimum, over stochastic kernels common to all labels in $J$, of the supremum of the total variation error. By exact equivalence it has the same value for the triple, word and payoff observations. Use row measures and total variation equal to half the $\ell^1$ distance. Write $\|f\|_{\rm unif}=\sup_{0\le\tau\le U}\sum_{x\in X}|f_\tau(x)|$ for signed fields. Put

$$
A=L-\tfrac12,\qquad B=L-1,\qquad
a_m(k)=A k(k-1)+(B+m)k,\qquad c_L(\tau)=A\tau^2+B\tau.
$$

### 32.1. Second-order simulation of the physical law

**Theorem 32.1 (Second-order simulation by deletion and trimming).** For fixed $L\ge1$ and finite $U\ge0$, there is one intensity-independent kernel from the augmented reference to the physical triple, and hence to the word or payoff, with error $O_{L,U}(N^{-2})$ uniformly on $[0,U]$. Its error at zero is zero.

Proof. In this proof write $\pi=\pi_{N,\tau}$, $\mu=\mu_{N,\tau}$ and $\lambda_N=\mathbb E_\pi a_M(K)$ for $M=R+S$. Lemma 31.4 gives $D_N=1-a_m(k)/N+\rho_N$ with $0\le\rho_N\le a_m(k)^2/(2N^2)$ on all of $X$, including infeasible counts. By endpoint independence and the Poisson moments, $\lambda_N=c_L(\tau)+\tau\mathbb E_\pi M$ and $\mathbb E_\pi a_M(K)^2$ is uniformly bounded, since $a_m(k)\le(3L-2)k^2$. Dividing by $\mathbb E_\pi D_N=1-\lambda_N/N+\mathbb E_\pi\rho_N$ gives

$$
\mu=\pi+\pi(\lambda_N-a_m(k))/N+O_{\ell^1,L,U}(N^{-2}). \tag{32.1}
$$

Indeed the residual numerator is $\rho_N-\mathbb E_\pi\rho_N+(1-\mathbb E_\pi D_N)(\lambda_N-a_m(k))/N$. Its $\pi$-weighted norm is $O_{L,U}(N^{-2})$ since $0\le1-\mathbb E_\pi D_N\le\lambda_N/N$ and $\mathbb E_\pi|\lambda_N-a_M(K)|\le2\lambda_N$. The normalizer tends uniformly to one.

Define $q(x,y)$ as the off-diagonal flux rates. From $(r,s,k)$ delete two complete returns at rate $A k(k-1)$, or delete one at rate $Bk$, keeping the endpoint fragments. For each $r'<r$, jump to $(r',s,k-1)$ at rate $k$. For each $s'<s$, jump to $(r,s',k-1)$ at rate $k$. Omit negative target counts and use zero for all other entries, including $q(x,x)$. The exit rate is $a_m(k)$ and the signed generator is $Q=q-\operatorname{diag}(a_m(k))$. Use the stochastic row $I(x,\cdot)+Q(x,\cdot)/\max\{N,a_m(k)\}$. Its distance in $\ell^1$ from the Euler row $I(x,\cdot)+Q(x,\cdot)/N$ is $2(a_m(k)/N-1)_+\le2a_m(k)^2/N^2$, so averaging the clipping costs $O_{L,U}(N^{-2})$.

For $\tau>0$ the off-diagonal inflow divided by $\pi(x)$ is $c_L(\tau)+\tau[g_r(u)+g_s(u)]$, where $g_i(u)=\sum_{j=1}^{L-1-i}u^j$. The complete returns give the Poisson factors $\tau^2$ and $\tau$. The incoming trimmed sources have one extra complete return and an extra fragment length $j$, giving $\tau u^j$ each. For $e_u=\mathbb E_\pi R=\mathbb E_\pi S=u/(1-u)-Lu^L/(1-u^L)$,

$$
|g_i(u)-e_u|\le u^{L-i}/(1-u)+Lu^L/(1-u^L).
$$

Averaging over $i$ of mass $u^i/h$ gives at most $4Lu^L$ for $u\le1/2$, which holds uniformly for all sufficiently large $N$. Thus $\|\pi q-\pi\lambda_N\|_1\le8L\tau u^L=8L\tau^2/N$. The signed flow is $\pi Q=\pi q-\pi a_m(k)$ and has total mass zero. For $L=1$ both trimming terms and their residual vanish. At $\tau=0$ there is no jump and all laws equal the origin mass. The inflow estimate, clipping bound and (32.1) give the claimed error. Sample a uniform word on each feasible output fibre, with the all-old fallback on infeasible triples, and apply the literal payoff if desired. Total variation contracts under these kernels. $\square$

### 32.2. The exact first-order variational limit

**Theorem 32.2 (Sharp variational coefficient on the whole interval).** For every fixed integer $L\ge1$ and every finite $U\ge0$, define

$$
\begin{aligned}
b_\tau(x)&=\mathbf 1_{m(x)=0}p_\tau(k)[c_L(\tau)-a_0(k)],\\
w_\tau(x)&=\tau^{m(x)/L}p_\tau(k),\qquad
C_H(\tau,y)=\sum_{x\in X}w_\tau(x)H(x,y),\\
V(L,U)&=\inf_H \tfrac12\|b+C_H\|_{\rm unif}.
\end{aligned}
$$

The admissible matrices have finitely many nonzero off-diagonal rates, each nonnegative, and diagonal equal to the negative row exit rate. The source row exit rate may be any finite value at $m<L$, is at most one at $m=L$, and is zero at $m>L$. Destinations are unrestricted in $X$. Then

$$
\lim_{N\to\infty}N\delta_N([0,U])=V(L,U).
$$

Proof. Let $\nu_\tau$ be the law on the unmarked rows $(0,0,k)$ with count probabilities $p_\tau(k)$. The endpoint mean satisfies $\mathbb E_\pi M\le L(L-1)u$ for $u\le1$, and the marked probability is $1-h^{-2}\le\mathbb E_\pi M$. From (32.1), removing the term $\pi(\tau\mathbb E_\pi M-Mk)$ costs at most $2\tau\mathbb E_\pi M$ in the first-order field. Replacing $\pi(c_L-a_0)$ by $\nu_\tau(c_L-a_0)$ costs $2(1-h^{-2})\mathbb E_{p_\tau}|c_L-a_0|$. Hence

$$
N(\mu_N-\pi_N)=b+O_{\rm unif,L,U}(N^{-1}+N^{-1/L}). \tag{32.2}
$$

For $L=1$ the endpoint means and marked terms vanish exactly. The tails of $b$ in $k$ vanish uniformly by bounding $p_\tau(k)\le U^k/k!$ against a quadratic. The identity kernel gives error $O_{L,U}(1/N)$. If $U=0$ the identity is exact and $H=0$ gives $V=0$, so assume $U>0$.

Take unrestricted stochastic kernels $K_N$ within $N^{-2}$ of the infimum. Contraction and (32.2) give $\|\pi_NK_N-\pi_N\|_{\rm unif}=O_{L,U}(1/N)$. Since $\pi_N\to\nu$ uniformly in $\ell^1$, this implies $\nu K_N\to\nu$. For a fixed unmarked atom $y=(0,0,j)$, from any subsequence one can extract a further subsequence with $K_N((0,0,k),y)\to t_k$ for every $k$. The uniform Poisson tail bound gives $\sum_k t_k\tau^k/k!=\tau^j/j!$ on $[0,U]$. These power series converge absolutely on bounded disks and equality on that interval forces equality of coefficients. Thus $t_j=1$, and $K_N(y,y)\to1$ for every fixed unmarked $y$. The uniform tails of $b$ and the bound $\|K_N(y,\cdot)-I(y,\cdot)\|_1=2(1-K_N(y,y))$ now give $bK_N\to b$ uniformly.

Set $R_N=N(\pi_N K_N-\pi_N)$, which is uniformly bounded. Applying (32.2) and the last convergence gives $N(\mu_NK_N-\pi_N)=b+R_N+o_{\rm unif}(1)$. Write $H_N(x,y)=N^{1-m(x)/L}(K_N-I)(x,y)$. Then exactly

$$
h^2 R_N(\tau,y)=\sum_{x\in X}w_\tau(x)H_N(x,y). \tag{32.3}
$$

The row rate is bounded by $N^{1-m/L}$. Erasing $m>L$ rows costs $O_{L,U}(N^{-1/L})$ in (32.3), since each such rate is at most $N^{-1/L}$ and $\sum_x w_\tau(x)$ is uniformly bounded. For each fixed $N$ the remaining rows have rate at most $N$, so deleting source counts above $J$ costs at most $2NL^2\max(1,U)^2\sum_{k>J}U^k/k!$. With finitely many source rows retained, discard off-diagonal destination counts above $D\ge J$ and recompute each diagonal. The error is at most twice $\max(1,U)^2$ times the sum of the discarded rates, tending to zero as $D\to\infty$ for these finitely many finite-rate rows. The resulting matrix is admissible. Choose $J,D$ separately for each $N$ to make the two truncation errors at most $1/N$. As $h^2\to1$ uniformly and $R_N$ is bounded, the resulting $C_H$ differs from $R_N$ by $o_{\rm unif}(1)$. This proves $V(L,U)\le\liminf_N N\delta_N([0,U])$ and includes kernels with unbounded output counts.

Conversely fix any admissible $H$ and use row $I(x,\cdot)+N^{m(x)/L-1}H(x,\cdot)$. For $m<L$ the factors tend to zero on the finitely many active rows, the $m=L$ cap already gives a stochastic row, and every $m>L$ row is the identity. For large $N$ this is one common stochastic kernel $K_N$. Formula (32.3) gives $R_N=C_H/h^2\to C_H$, and $bK_N\to b$ since the unmarked exit probabilities are $O(1/N)$. By (32.2) the scaled uniform error tends to $\|b+C_H\|_{\rm unif}/2$. Taking the infimum proves the reverse inequality. Equivalently one can take decreasing infima with sources and destinations both restricted to counts at most $J$ and send $J\to\infty$, since every admissible matrix eventually lies in those cutoffs. $\square$

### 32.3. Attainment for small caps

**Theorem 32.3 (Explicit common kernels for small caps).** For $0<U\le1/256$, let $\alpha=c_L(U)/(1+e^U)$. A common kernel from the physical experiment to the augmented reference attains the first-order coefficient $\alpha$. The interval deficiency is $\alpha/N+O_U(N^{-2})$ for $L=1$ and $\alpha/N+O_{L,U}(N^{-1-1/L})$ for $L\ge2$. At $U=0$ it is zero.

Proof. Lemma 31.3 on $\{0,U\}$ gives $(q_N-p_N)/(1+q_N)$, where $q_N=1/Z$ and $p_N=(e^U h^2)^{-1}$ are the physical and reference masses of the null atom under $U$. Write $d_N=1-Z/(e^U h^2)$. Then the pair deficiency is $p_Nd_N/(1+p_N-d_N)$. By Lemma 31.4 and $h=1+O_{L,U}(N^{-1/L})$, it is $\alpha/N+O_{L,U}(N^{-1-1/L})$, with $O_U(N^{-2})$ for $L=1$ since $h=1$ and $M=0$. This is the interval lower bound.

For the upper bounds put $d=c_L(U)$, $\gamma=1/(1+e^U)$ and $x=\tau/U$. Use a count kernel $I+G/N$ leaving the endpoint fragments fixed, where $G$ has bounded exit rates specified below and its diagonal is minus the exit rate. For large $N$ the rows are stochastic. Formula (32.1) with the bound $2\tau\mathbb E_\pi M$ shows that the signed first-order field after this kernel is the endpoint product law times $p_\tau(c_L(\tau)-a_0)+p_\tau G$. The $\ell^1$ remainder in the output law is $O_{L,U}(N^{-1-1/L})$ and improves to $O_U(N^{-2})$ for $L=1$. Indeed removing the endpoint term costs $2\tau\mathbb E_\pi M/N$ and the correction $(\mu_N-\pi_N)G/N$ is $O_{L,U}(N^{-2})$ by the uniform absolute row-sum bound on $G$. Below, $g_k(x)$ are the coordinates of the count field divided by $d e^{-Ux}$. They sum to zero, so with $f(x)=\sum_k(g_k(x))_+$ the coefficient at label $\tau$ is $d e^{-Ux} f(x)$. We have $1/2-U/4\le\gamma\le1/2$ by the derivative bound $|\frac{d}{dt}(1+e^t)^{-1}|\le1/4$.

For $L\ge2$ use only the row $0\to k$ of rates $\alpha w_k$ for $k\ge1$, where $w_k=U^k(a_0(k)-d)/(k!d)$. With $\rho=A/B\le3/2$, $d/B=U(1+\rho U)\le2U<1$, so the weights are positive. They sum to one because $\sum_k U^k a_0(k)/k!=e^U d$ and $a_0(0)=0$. With $\phi=(x+\rho U x^2)/(1+\rho U)$,

$$
g_0=\phi-\gamma,\qquad
g_k=\gamma w_k-v_k,\qquad
v_k=U^k x^k(a_0(k)/d-\phi)/k!\quad(k\ge1).
$$

Here $v_k\ge0$, $0\le\phi\le x$, $|\phi-x|\le3U/2$ and $1-3U/2\le\phi'\le2$. On $[0,1/4]$, $v_k/w_k\le x/(1-2U)\le32/127<\gamma$. Thus $g_0<0$, the other coordinates are nonnegative, and $e^{-Ux}f=e^{-Ux}(\gamma-\phi)\le\gamma$. On $[1/4,3/4]$, compare the first two coordinates to $x-1/2,1/2-x$. Since $w_1=(1+\rho U)^{-1}-U$ and $v_1=x/(1+\rho U)-Ux\phi$, the coordinate differences are at most $7U/4$ and $4U$. The positive tail from $k\ge2$ is at most $\gamma(1-w_1)\le5U/4$. By the Lipschitz bound of one for the positive part, $f\le 1/4+7U<\gamma$.

On $[3/4,1]$ those bounds give $g_0>0$ and $g_1<0$, so $f=g_0+\sum_{k\ge2}(g_k)_+\le2$. For $k\ge2$, $\sup|v_k'|\le(U^k/k!)(k a_0(k)/d+2)$. Summing this bound gives at most $17U$. In detail, using $d\ge BU$ and $e^U\le2$, the contributions from $A k^2(k-1)/d$, $Bk^2/d$ and $2$ are bounded by $\rho(U^2+2U)e^U\le9U$, $Ue^U+e^U-1\le4U$ and $2(e^U-1)\le4U$, respectively. The positive tail converges uniformly by domination by $\gamma w_k$ and is $17U$-Lipschitz by the summed derivative bounds. Hence $(e^{-Ux}f)'$ is at least $e^{-Ux}(1-(41/2)U)>0$ almost everywhere on this last interval. Absolute continuity gives increase to $e^{-U}f(1)=e^{-U}(1-\gamma)=\gamma$, since $v_k(1)=w_k$ and $\phi(1)=1$.

For $L=1$ use two rows. Send $0\to1$ at rate $\alpha$, and $1\to k$ for $k\ge2$ at rates $(d+\alpha/U)w_k$, where now $d=U^2/2$ and $w_k=U^k(a_0(k)-d)/(k!(1+U)d)$. These weights are positive. They sum to one because the contributions of the two zero-$a_0$ atoms to $\sum_k U^k(a_0(k)-d)/k!=0$ are $-(1+U)d$. The coordinates are

$$
\begin{aligned}
g_0&=x^2-\gamma,\qquad g_1=(1-x)[\gamma-Ux(1+x)],\\
g_k&=x(\gamma+U)w_k-v_k,\qquad
v_k=U^{k-2}x^k[k(k-1)-U^2 x^2]/k!\quad(k\ge2).
\end{aligned}
$$

Thus $g_1\ge0$ and $v_k\ge0$ throughout, and $v_k(1)=(1+U)w_k$. On $[0,1/4]$ we have $g_0<0$. The bound $v_k(x)/v_k(1)\le x^2/(1-U^2/2)\le x(\gamma+U)/(1+U)$ follows from $(1/4)/(1-U^2/2)<(1/2-U/4)/(1+U)$. Thus $g_k\ge0$ for $k\ge2$ and $e^{-Ux}f=e^{-Ux}(\gamma-x^2)\le\gamma$.

On $[1/4,3/4]$ compare the first three coordinates to $x^2-1/2,(1-x)/2,x/2-x^2$. Their positive sum is at most $7/16$, by splitting at $1/2$ and $1/\sqrt2$. Since $w_2=(1-U^2/2)/(1+U)$, $1-w_2\le3U/2$. The first three coordinate differences are bounded by $U/4,5U/4,9U/4$. For the third, use $v_2=x^2-(U^2/2)x^4$ and $|\gamma+U-1/2|\le U$. The positive tail from $k\ge3$ is bounded by $(\gamma+U)(1-w_2)\le9U/4$. Thus $f\le7/16+6U<\gamma$.

On $[3/4,1]$, $g_0>0$ and $g_2/x\le 1/2+U-(3/4)(1-U^2/2)<0$. We have $(g_0+g_1)'=2x-\gamma+U(3x^2-1)\ge1$. Setting $j=k-2\ge1$ in $v_k$ gives $\sup|v_k'|\le (U^j/j!)[j+2+U^2(j+4)]$. Their sum is bounded by $(3+5U^2)Ue^U\le12U$. The sum of the derivatives of the birth terms on $k\ge3$ is at most $9U/4$. By domination by $(\gamma+U)w_k$ the positive tail converges uniformly, and the sum of derivative bounds makes it $15U$-Lipschitz. Hence $f=g_0+g_1+\sum_{k\ge3}(g_k)_+\le2$ and $(e^{-Ux}f)'\ge e^{-Ux}(1-17U)>0$ almost everywhere. At $x=1$, $g_1=0$, the tail from $k\ge2$ is $(\gamma-1)w_k$ coordinatewise, and $e^{-U}f(1)=\gamma$.

In both constructions the scaled first-order error is bounded by $d\gamma=\alpha$ with equality at both endpoints. At zero the finite-$N$ error is exactly $\alpha/N$ by the birth row. Parsing the word, or reconstructing it first from its payoff fibre, implements these same kernels for the two physical experiments. The uniform remainders and the pair lower bound prove the expansions. $\square$

### 32.4. Positive-label obstruction at larger caps

**Theorem 32.4 (A strict gap above every null-pair bound).** For $U\ge6$ and all $L\ge1$, the label pair $\{3,6\}$ gives a lower coefficient for $V(L,U)$ strictly above $\sup_{0\le t\le U}c_L(t)/(1+e^t)$. The same conclusion holds for $L=1$ and $U\ge4$ using $\{2,4\}$. In both regimes

$$
\liminf_{N\to\infty}N\big[\delta_N([0,U])-\sup_{0\le t\le U}\delta_N(\{0,t\})\big]>0.
$$

Proof. Put $\Delta_t=\mu_{N,t}-\pi_{N,t}$ and $S_0=\{r=s=0\}$. From (32.2), $\Delta_t=b_t/N+O_{\ell^1,L,U}(N^{-1-1/L})$, where $b_t$ is supported on $S_0$ and has sum zero there. In particular the marked restriction and $\Delta_t(S_0)$ are of the remainder order. For a pair $x<y$ of strictly positive labels the likelihood ratios on $S_0$ are $(y/x)^k e^{x-y}(h_x/h_y)^2$ for the reference and $(y/x)^k Z_x/Z_y$ for the physical law at feasible counts. Both increasing ratios tend at each fixed $k$ to $(y/x)^k e^{x-y}$. Since $16<e^3<32$ and $4<e^2<8$, their common cut is eventually $k\ge j$, with $j=5$ for $\{3,6\}$ and $j=3$ for $\{2,4\}$. Both physical masses vanish at infeasible counts, which respect the weak sign of the cut.

The half-$\ell^1$ contribution on $S_0$ for either law is its signed $y$-minus-$x$ mass on the cut minus half its signed mass on $S_0$. The change of the marked contribution is bounded by $(\|\Delta_x|_{X\setminus S_0}\|_1+\|\Delta_y|_{X\setminus S_0}\|_1)/2$. Thus the reference-minus-physical TV gap has coefficient $R_y(j)-R_x(j)$ at order $1/N$, with remainder $O_{L,U}(N^{-1-1/L})$, where

$$
R_t(j)=A t^2[p_t(j-2)+p_t(j-1)]+Bt p_t(j-1).
$$

Indeed, the mass of $b_t$ on the cut is $-R_t(j)$ by shifting the two Poisson factorial moments over $k\ge j$ and subtracting the normalizing $c_L(t)$ times the Poisson tail. Triangle inequality and contraction imply that every common kernel has maximal pair error at least half the TV gap. The first-order coefficient is therefore bounded below by $(R_y(j)-R_x(j))/2$.

For $j=5$, put $E=e^3$. Substitution gives the coefficient

$$
D_L=A(1620/E^2-567/(16E))+B(162/E^2-81/(16E)).
$$

The exponential series gives $8/3<e\le87/32<11/4$ by bounding the tail from $1/4!$ by $(1/24)/(1-1/5)$. This proves both cut brackets and $E<21$. The coefficients of $A,B$ are respectively greater than $(1620-567\cdot21/16)/21^2>3/2$ and $(162-81\cdot21/16)/21^2>0$. Thus $D_L>3A/2$. For $L=1$ and $j=3$, $e^t R_t(3)=(t^2/2)(t+t^2/2)$ takes values $8,96$ at $2,4$. The lower coefficient is $48e^{-4}-4e^{-2}>2e^{-2}$, with gap $6e^{-4}(8-e^2)>0$.

The exact null-pair formula used in Theorem 32.3 applies uniformly in $t\in[0,U]$ by Lemma 31.4. It gives $N\delta_N(\{0,t\})=c_L(t)/(1+e^t)+O_{L,U}(N^{-1/L})$, including zero, with $O_U(N^{-1})$ for $L=1$. The global bounds on $t^2e^{-t}$ and $te^{-t}$ give $\sup_{t\ge0} c_L(t)/(1+e^t)\le4A/e^2+B/e<3A/2$, since $e>2$ and $B\le A$. At $L=1$ the bound is $2e^{-2}$. These bounds and the two positive-label estimates prove the strict gaps. $\square$

### 32.5. Sources and proof status

The ordinary proofs use the same word and payoff as §§30–31. The authored proof notes are q61-augmented-poisson-second-order-garbling-proof.txt, q61-poisson-sharp-interval-variational-proof.txt, q61-poisson-small-cap-exact-deficiency-proof.txt, q61-poisson-small-cap-endpoints-proof.txt, and q61-poisson-large-cap-two-label-obstruction-proof.txt. The limiting variational formula holds at every finite cap. Its closed-form evaluation beyond the small-cap range, sharpness of the order in Theorem 32.1, formalization of these claims, and the general Q6.1 exact-value and field-membership questions remain open. [Meyerovitch and Young, arXiv:2603.21449v1, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 33. Sharp second-order simulation and linear growth of the first-order coefficient

### 33.1. A fixed-label obstruction to augmented-to-physical simulation

**Theorem 33.1 (Sharp second-order augmented-to-physical deficiency).** In the one-loop experiment of §§30–32, fix an integer $L\ge1$ and $0<U<\infty$. Let $\widetilde\delta_N(J)$ denote the deficiency from the endpoint-augmented Poisson observation to the actual word on labels $J$, with a common kernel across $J$ and TV equal to half the $\ell^1$ distance. Then $\widetilde\delta_N([0,U])=\Theta_{L,U}(N^{-2})$. The same lower order holds on a fixed set of $2L+2$ labels in $[0,U]$, independent of $N$. Both statements apply to the literal payoff $aN-(a-b)P$ of this instance, where $P$ is the private edge count.

Proof. Use $A=L-\tfrac12$, $B=L-1$ and $c_L(t)=At^2+Bt$ as in §32, with $t=\tau$. Write $v=t^{1/L}$, $u=vN^{-1/L}$, $h_N(v)=\sum_{j=0}^{L-1}u^j$, and $Z_\ast(v)=e^t h_N(v)^2$. The parsed physical weight for $(r,s,k)$ has private length $P=r+s+Lk$. The all-old word is unique and has weight one, so its probability is $1/Z$, where $Z$ is the physical normalizer. The observed payoff identifies $P$ because $a>b$. The payoff map and uniform sampling within each attained payoff fibre give exact common kernels in both directions, including at $t=0$. Contraction and composition give equality of the two deficiencies. The all-old word and the top payoff $aN$ have the same singleton mass. Theorem 32.1 gives the upper bound on the full interval.

Let $m=r+s$, and for $0\le j<k$ put $d_j=m+Bk+j$. For feasible triples the coefficient ratio $D_N(m,k)$ is $\prod_{j<k}(1-d_j/N)$ and it is zero otherwise. Put $a_m(k)=\sum_{j<k}d_j$ and $b_m(k)=\sum_{i<j<k}d_i d_j$. Uniformly in $m,k$ for $N\ge2B$,

$$
D_N=1-a_m(k)/N+b_m(k)/N^2+E_N,\qquad
|E_N|\le a_m(k)^3/(2N^3).
$$

In a feasible row this follows by the Bonferroni inequalities for the probability of no occurrence in independent Bernoulli trials of probabilities $d_j/N$. The error is bounded by the third elementary symmetric sum, at most $(a_m/N)^3/6$. In an infeasible row $k\ge1$ and $d_{k-1}=m+Lk-1\ge N$. For $x=a_m/N\ge1$, both $x-1$ and $b_m/N^2$ are in $[0,x^2/2]$, which gives the bound there as well.

Under the reference law $\pi=\pi_{N,t}$, $M=R+S$ is independent of $K\sim\operatorname{Pois}(t)$. With $\alpha_N=\mathbb E_\pi a_M(K)$ and $\gamma_N=\mathbb E_\pi b_M(K)$ one has $Z/Z_\ast=\mathbb E_\pi D_N$. Since $a_m(k)=A(k)_2+(B+m)k\le(3L-2)k^2$, the second, fourth and sixth Poisson moments are bounded uniformly on $[0,U]$. Here $(k)_j$ denotes the falling factorial and $\mathbb E(K)_j=t^j$ by a shift of the Poisson sum. In particular $Z/Z_\ast\to1$ uniformly. Taking expectations in the coefficient expansion and then reciprocals gives

$$
F_N(v):=Z_\ast/Z
=1+\alpha_N/N+(\alpha_N^2-\gamma_N)/N^2+O_{L,U}(N^{-3}).
$$

Independence gives $\alpha_N=c_L(t)+2t e(u)$ with $e(u)=\mathbb E_\pi R$. The finite geometric sum gives $e(u)=u/(1-u)-Lu^L/(1-u^L)=\sum_{j=1}^{L-1}u^j-Bu^L+O_L(u^{L+1})$ for $0\le u\le1/2$. For $L=1$ the mean is zero. In the second-order bracket we may replace $\alpha_N$ by $c_L(t)$ and $\gamma_N$ by $\mathbb E b_0(K)$ at a cost $O_{L,U}(u)$, because $\Pr(M>0)=O_L(u)$ and $b_m(k)\le a_m(k)^2/2$ uniformly in $m$.

For $m=0$, summing squares of $Bk+j$ gives $\sum_{j<k}d_j^2=(B^2+B+\tfrac13)k^3-Ak^2+k/6$. Also $(k)_2^2=(k)_4+4(k)_3+2(k)_2$ and $k(k)_2=(k)_3+2(k)_2$. In $2b_0=a_0^2-\sum d_j^2$, the degree-four and degree-three coefficients after expectation are therefore $A^2$ and $4A^2+2AB-(B^2+B+\tfrac13)$. Subtracting $\mathbb E b_0(K)$ from $c_L(t)^2$ leaves quartic coefficient $A^2/2$ and cubic coefficient $-C_3$, where $C_3=B^2/2+B+1/3>0$. Combining the expansions yields

$$
F_N(v)=1+\frac{c_L(t)+2t\sum_{j=1}^{L-1}u^j}{N}
+\frac{d_{\le2}(t)-C_3t^3+(A^2/2)t^4}{N^2}
+O_{L,U}(N^{-2-1/L}),
$$

where $d_{\le2}$ is a polynomial of degree at most two and includes the term $-2Bt^2$ from the endpoint mean. The error bound follows from $N^{-3}+u/N^2+t u^{L+1}/N=O_{L,U}(N^{-2-1/L})$. At $t=0$, $F_N=1$. For $L=1$ the exact expression is $e^t/(1+t/N)^N$, with second-order polynomial $-t^3/3+t^4/8$.

For any common kernel $Q$, write $\mathrm{old}$ for the all-old word or top payoff singleton as appropriate. Its scaled response is

$$
F_Q(v):=Z_\ast(v)(\pi_{N,v^L}Q)(\{\mathrm{old}\})
=\sum_{r,s,k} Q((r,s,k),\{\mathrm{old}\})\,N^{-(r+s)/L}
  \frac{v^{r+s+Lk}}{k!}.
$$

This series has nonnegative coefficients and converges at each finite $v\ge0$ by comparison with $Z_\ast(v)$. For step $\eta>0$ the finite forward difference is
$\Delta_\eta^q f(0)=\sum_{j=0}^q(-1)^{q-j}\binom qj f(j\eta)$.
On $v^d$ it equals $q!S(d,q)\eta^d$, where $S(d,q)$ counts partitions of $d$ elements into $q$ nonempty blocks. Indeed inclusion-exclusion counts the maps onto $q$ labelled elements. The formula includes $d=0$ with the constant monomial equal to one, and vanishes for $d<q$. Termwise differencing is valid on the finite set by absolute convergence, so $\Delta_\eta^q F_Q(0)\ge0$ for every $Q$.

Take $q=2L+1$, with $\eta>0$ fixed and $q\eta\le U^{1/L}$. Use exactly the labels $t_j=(j\eta)^L$, $0\le j\le q$. If the maximum TV error there is $\varepsilon$, the singleton estimates and the difference sign imply

$$
\varepsilon\ge\frac{(-\Delta_\eta^q F_N(0))_+}{W_N},\qquad
W_N=\sum_{j=0}^q\binom qj e^{(j\eta)^L}h_N(j\eta)^2
\le 2^q e^U L^2
$$

for $N\ge U$. The difference kills all terms of degree at most $2L$ in $v$, including the entire order-$1/N$ bracket even with its fractional powers of $t$. With $L,U,\eta$ fixed, the expansion gives

$$
\lim_{N\to\infty} -N^2\Delta_\eta^q F_N(0)
=q!\left[C_3 S(3L,q)\eta^{3L}-(A^2/2)S(4L,q)\eta^{4L}\right]=:D_\eta.
$$

The Stirling numbers are positive since $4L\ge3L\ge q$. Choosing $\eta^L\le C_3S(3L,q)/(A^2S(4L,q))$ makes $D_\eta\ge q!C_3S(3L,q)\eta^{3L}/2>0$, which is possible for every $U>0$. Taking the infimum over kernels gives the finite-label $\liminf N^2\widetilde\delta_N\ge D_\eta/(2^q e^U L^2)>0$. Restriction gives the same lower bound on $[0,U]$. This estimate allows arbitrary $N$-dependence of the common kernel. At $L=1$ the difference limit with its original sign is $-2\eta^3+9\eta^4/2$ and $W_N=(1+e^\eta)^3$ exactly. This gives the lower bound $(2\eta^3-9\eta^4/2)/(1+e^\eta)^3$ for $0<\eta<4/9$ with $3\eta\le U$. $\square$

### 33.2. Large caps in the physical-to-augmented direction

**Theorem 33.2 (Linear large-cap growth of the first-order coefficient).** Fix an integer $L\ge1$, and let $V(L,U)=\lim_{N\to\infty}N\delta_N([0,U])$ be the physical-to-augmented coefficient from Theorem 32.2, with the same value for the actual word and literal payoff. Let $\phi(z)=e^{-z^2/2}/\sqrt{2\pi}$. Then

$$
3A\phi(1)\le\liminf_{U\to\infty}\frac{V(L,U)}{U}
\le\limsup_{U\to\infty}\frac{V(L,U)}{U}\le6A\phi(1).
$$

For all finite $U\ge0$, $V(L,U)\le\sqrt{(3AU+B)^2/2+6A^2U}$. The large-cap bounds take $N\to\infty$ at each fixed finite $U$ first.

Proof. Use the variational formula of Theorem 32.2. In the unmarked row $(0,0,k)$ let $\rho_k=2A(k)_2+Bk$ be the rate to $(0,0,k+1)$, and set rates in the marked rows to zero. Truncating to $k\le J$ gives an admissible finite-support matrix, since $m=0<L$ for each active source. The residual field $F_t$ obtained by adding the full signed flow to $b_t$ is the uniform $\ell^1$ limit of these truncated fields on each fixed $[0,U]$. Indeed the norm of the omitted flow is bounded by $2\sum_{k>J}\rho_k U^k/k!$. Thus $V(L,U)\le\sup_{0\le t\le U} f(t)$ with $f(t)=\|F_t\|_1/2$.

Only the unmarked coordinates remain. At $t>0$, incoming flow divided by $p_t(k)$ is $k\rho_{k-1}/t$ for $k\ge1$ and zero for $k=0$. Subtracting the outgoing rate and adding $c_L(t)-a_0(k)$ gives

$$
F_t(0,0,k)=p_t(k)\left[A\{t^2-3(k)_2+2(k)_3/t\}
+B\{t-2k+(k)_2/t\}\right]
=p_t(k)\left[(3A+B/t)C_2(k;t)+(2A/t)C_3(k;t)\right],
$$

where $C_j(k;t)$ are the Poisson–Charlier polynomials defined by $e^{-tw}(1+w)^k=\sum_{j\ge0} C_j(k;t)w^j/j!$. In particular $C_2=(k)_2-2tk+t^2$ and $C_3=(k)_3-3t(k)_2+3t^2k-t^3$. At $t=0$, both $b_0$ and the flow vanish because the Poisson law is supported at zero and $\rho_0=0$.

For $K\sim\operatorname{Pois}(t)$, the expectation of the product of the generating functions at $w$ and $z$ is $e^{twz}$. Coefficients can be compared by locally uniform absolute convergence, using the finite Poisson exponential moments. Consequently $\mathbb E C_2^2=2t^2$, $\mathbb E C_3^2=6t^3$ and $\mathbb E C_2 C_3=0$. Cauchy–Schwarz gives $f(t)\le\sqrt{(3At+B)^2/2+6A^2t}$, which is nondecreasing for $t\ge0$ and proves the finite-cap bound.

Let $Z_t=(K-t)/\sqrt t$. Its characteristic function $\exp(t(e^{iw/\sqrt t}-1-iw/\sqrt t))$ tends to $e^{-w^2/2}$. The centered Poisson moments give $\mathbb E Z_t^2=1$ and $\mathbb E Z_t^4=3+1/t$, so $|Z_t^2-1|$ is uniformly integrable for $t\ge1$. Since $C_2(K;t)/t=Z_t^2-1-Z_t/\sqrt t$, its absolute mean tends to $\mathbb E|Z^2-1|=4\phi(1)$ for a standard normal $Z$. The last equality follows by integrating $(z^2-1)\phi(z)=-(z\phi(z))'$ on $[1,\infty)$, using symmetry and $\mathbb E(Z^2-1)=0$. After dividing $f(t)$ by $t$, the terms from $B/t$ and $(2A/t)C_3$ contribute at most $B/(\sqrt2 t)$ and $\sqrt6 A/\sqrt t$, respectively, by the second moments. Hence $f(t)/t\to6A\phi(1)$. On each fixed compact range $f$ is bounded by the finite-cap estimate. For any $\epsilon>0$, take $T$ so that $f(t)\le(6A\phi(1)+\epsilon)t$ for $t\ge T$. Taking the supremum on $[0,U]$ and then $U\to\infty$ proves the upper limit bound.

For the lower bound take a fixed pair $0<x<y\le U$ with noninteger crossover $\zeta=(y-x)/\log(y/x)>1$ and put $d=\lfloor\zeta\rfloor+1$. The unmarked likelihood ratios in §32.4 converge to $(y/x)^{k-\zeta}$ at each fixed $k$. Both increase in $k$ on their common support, and the strict inequalities at $d-1,d$ yield the same cut $k\ge d$ for large $N$. Infeasible physical counts have zero mass at both labels. By (32.2) the first-order signed correction on marked rows and its total mass on unmarked rows both vanish. The factorial-moment shifts over $k\ge d$ used in §32.4 give $-R_t(d)$ for the correction on the cut, where

$$
R_t(d)=At^2[p_t(d-2)+p_t(d-1)]+Bt p_t(d-1).
$$

The reference-minus-physical pairwise TV gap is $(R_y(d)-R_x(d))/N+O_{L,U}(N^{-1-1/L})$. Contraction and the triangle inequality bound this gap by twice the maximum error of any common kernel at the pair. Taking $N\to\infty$ at the fixed labels after taking the deficiency infimum yields $V(L,U)\ge(R_y(d)-R_x(d))/2$.

For large integers $n$, set $M=n+\tfrac13+n^{-1/2}$ and take $x=M-\sqrt n$, $y=M+\sqrt n$. Writing $\theta=\sqrt n/M$, the expansion $\log(y/x)=2(\theta+\theta^3/3+O(\theta^5))$ gives

$$
\zeta=M-\frac{n}{3M}+O(n^2/M^3)
     =n+n^{-1/2}+O(n^{-1}).
$$

Thus $x>0$ and $n<\zeta<n+1$ for all sufficiently large $n$, and the strict crossover lies at cut $d=n+1$. For $j=n+i$ with $i\in\{-1,0\}$, Stirling's formula gives $\sqrt n\,p_x(j)\to\phi(1)$. Indeed with $v=(x-j)/j=-n^{-1/2}+O(n^{-1})$, one has $\log(\sqrt{2\pi j}\,p_x(j))=j(\log(1+v)-v)+O(j^{-1})\to-1/2$. Since $\sqrt n\log(y/x)\to2$ and $2+j-\zeta\to2+i$, the likelihood ratio identity gives

$$
\frac{y^2p_y(j)-x^2p_x(j)}{n}
=\left(\frac{x}{n}\right)^2\sqrt n\,p_x(j)\,
   \sqrt n\left[(y/x)^{2+j-\zeta}-1\right]\ \longrightarrow\ 2(2+i)\phi(1).
$$

The same identity with exponent $1+n-\zeta$ shows $yp_y(n)-xp_x(n)=O(1)$. Summing the two quadratic contributions yields $(R_y(n+1)-R_x(n+1))/(2n)\to3A\phi(1)$. For every sufficiently large real cap $U$, choose $n=\lfloor U-2\sqrt U\rfloor$. Then $n/U\to1$ and $y=n+\sqrt n+\tfrac13+n^{-1/2}\le U$. Applying the fixed-pair bound for each such cap and sending $U\to\infty$ gives the lower limit bound. This also covers $L=1$, where $B=0$. $\square$

### 33.3. Sources and proof status

These ordinary proofs use the one-loop witness and literal payoff of §§30–32. The authored notes are q61-poisson-second-order-sharp-obstruction-proof.txt and q61-poisson-large-interval-growth-proof.txt. Theorem 33.1 supplies the sharpness left open in §32.5. Determining the exact second-order deficiency coefficient and an exact large-cap slope are further questions. [Meyerovitch and Young, arXiv:2603.21449v1, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 34. Exact large-interval slope of the first-order Poisson deficiency

**Theorem 34.1 (Exact large-interval slope).** Fix an integer $L\ge1$ in the one-loop witness of §§30–33. Let $\delta_N([0,U])$ be the deficiency from the physical word, or equivalently the literal payoff $aN-(a-b)P$, to the endpoint-augmented Poisson observation, using one common kernel and half-$\ell^1$ total variation. For $V(L,U)=\lim_{N\to\infty}N\delta_N([0,U])$ and the standard normal density $\phi$,

$$
\lim_{U\to\infty}\frac{V(L,U)}{U}=6(L-\tfrac12)\phi(1).
$$

The limit in $N$ is taken first, at each fixed finite $U$.

Proof. Put $A=L-\tfrac12$, $B=L-1$ and $p_t(k)=\Pr(\operatorname{Pois}(t)=k)$. For a row $x=(r,s,k)$ let $m=r+s$. Theorem 32.2 gives

$$
\begin{aligned}
w_t(x)&=t^{m/L}p_t(k),\\
b_t(x)&=\mathbf 1_{m=0}p_t(k)[At^2+Bt-A(k)_2-Bk],\\
C_H(t)&=\sum_{x\ne y}H(x,y)w_t(x)(\delta_y-\delta_x),\\
V(L,U)&=\inf_H\sup_{0\le t\le U}\tfrac12\|b_t+C_H(t)\|_1.
\end{aligned}
$$

Here $\delta_x$ is a unit mass and $H$ ranges over the finite generators with the row restrictions of Theorem 32.2. Theorem 33.2 gives $\limsup_{U\to\infty}V(L,U)/U\le6A\phi(1)$ using the generator $J$ with rate $2A(k)_2+Bk$ from $(0,0,k)$ to $(0,0,k+1)$ on every unmarked count. Its finite truncations are admissible and their fields converge uniformly in $\ell^1$ on each fixed $[0,U]$. The residual $F_t=b_t+C_J(t)$ has zero mass, is supported on the unmarked rows, and satisfies $\sup_{0\le t\le U}\|F_t\|_1=O_L(1+U)$. On those rows at $t>0$ the same theorem gives

$$
F_t(0,0,k)=p_t(k)\big[(3A+B/t)C_2(k;t)+(2A/t)C_3(k;t)\big],
$$

with $C_2=(k)_2-2tk+t^2$ and $C_3=(k)_3-3t(k)_2+3t^2k-t^3$ as in §33.2.

For large $U$, take $b=\lfloor U\rfloor$, $w=\lfloor U^{3/4}\rfloor$, $a=b-w$, and $h=\lfloor\sqrt U\rfloor$. Use the uniform prior on the positive integers $t\in[a,b]$. Let $j_0=a+h$, $j_1=b-h$, and use integer actions $i\in[j_0,j_1+1]$. For $j_0\le j\le j_1$ define

$$
\alpha_j=\frac{p_{j-h}(j)}{p_{j+h}(j)}
=e^{2h}\left(\frac{j-h}{j+h}\right)^j,\qquad
D_j(t)=\alpha_j\mathbf 1_{t=j+h}-\mathbf 1_{t=j-h}.
$$

The logarithm series gives $\log\alpha_j=2h-j\log((j+h)/(j-h))\le0$ and $|\log\alpha_j|=O(h^3/j^2)=O(U^{-1/2})$ uniformly. Hence $0<\alpha_j\le1$ and $\alpha_j=1+O(U^{-1/2})$. Define $G_t(i)=\sum_{j<i}D_j(t)$ over the permitted steps, and $g_t(i)=G_t(i)-\min_iG_t(i)$. At fixed $t$ there is at most one positive step and one negative step. With both present, the positive step occurs at $j=t-h$ before the negative step at $j=t+h$. The partial sums then take values in $[\alpha_{t-h}-1,\alpha_{t-h}]$. With one step their range also has diameter at most one. Thus $0\le g_t(i)\le1$.

For every row, including marked endpoints, the target exponent is $e(x)=k+m/L$, since $w_t(x)=e^{-t}t^{e(x)}/k!$. The unnormalized row-weighted reward increment from $j$ to $j+1$ is

$$
\sum_{t=a}^b w_t(x)[g_t(j+1)-g_t(j)]
=w_{j-h}(x)\left[\left(\frac{j+h}{j-h}\right)^{e(x)-j}-1\right].
$$

This uses the defining tie at exponent $j$. The increment has the sign of $e(x)-j$, so $i(x)=\min(j_1+1,\max(j_0,\lceil e(x)\rceil))$ maximizes posterior expected reward. For each unmarked source count $k\in[j_0,j_1]$, the actions of $k$ and $k+1$ tie exactly at the step $j=k$. For every other unmarked count they clamp to the same action.

For a signed field $S$ define

$$
\mathcal P(S)=\frac1{w+1}\sum_{t=a}^b\sum_x S_t(x)g_t(i(x)).
$$

For zero-mass $S_t$, the negative part has mass $\|S_t\|_1/2$, so $-\mathcal P(S)\le\sup_{0\le t\le U}\|S_t\|_1/2$. Each move $x\to y$ contributes a nonnegative rate times the posterior reward difference at row $x$, which is nonpositive by the choice of $i(x)$. Thus $\mathcal P(C_H)\le0$. Each upward move of $J$ contributes zero by the adjacent ties, giving $\mathcal P(C_J)=0$ by finite truncation and uniform convergence. As $b_t+C_H(t)$ has zero mass, taking the infimum in §32 gives $V(L,U)\ge-\mathcal P(F)$.

For $a+2h\le t\le b-2h$, both steps are present and $i(0,0,k)>j$ holds exactly when $k>j$ for every permitted step. The zero mass of $F_t$ allows $G_t$ in place of $g_t$ in the pairing. On the interior,

$$
G_t(i(0,0,k))=\alpha_{t-h}\mathbf 1_{k>t-h}-\mathbf 1_{k>t+h}
=\mathbf 1_{t-h<k\le t+h}+O(U^{-1/2}).
$$

The error contributes $O_L(\sqrt U)$ to the average pairing. The at most $4h$ boundary labels contribute $O_L((1+U)h/(w+1))$ by the residual norm bound and $0\le g_t\le1$. Both contributions are $o(U)$.

For $K\sim\operatorname{Pois}(t)$ put $Z_t=(K-t)/\sqrt t$. Uniformly over the interior labels,

$$
\frac1U\sum_{t-h<k\le t+h}F_t(0,0,k)
=\frac{3At}{U}\mathbb E\!\left[(Z_t^2-1)
  \mathbf 1_{-h/\sqrt t<Z_t\le h/\sqrt t}\right]+o(1).
$$

Indeed $C_2(K;t)/t=Z_t^2-1-Z_t/\sqrt t$ and $\mathbb E Z_t^2=1$. The second moments $\mathbb E C_2^2=2t^2$ and $\mathbb E C_3^2=6t^3$ from §33.2 bound the normalized $B/t$ and $2A/t$ terms by $O_L(U^{-1})$ and $O_L(U^{-1/2})$. Along any sequence $U\to\infty$ with an interior label at each $U$, we have $t/U\to1$, $h/\sqrt t\to1$, and $Z_t$ converges in distribution to a standard normal. The integrands are bounded on these windows, and the normal law has zero mass at the two limiting endpoints, so the expectation converges to the integral over $[-1,1]$. Applying this to every such sequence proves uniform convergence. The limiting normalized sum is

$$
3A\int_{-1}^1(z^2-1)\phi(z)\,dz=-6A\phi(1),
$$

using $(z\phi(z))'=(1-z^2)\phi(z)$. The interior prior mass tends to one, so $-\mathcal P(F)/U\to6A\phi(1)$. The lower bound from the pairing and the upper bound of Theorem 33.2 give the equality. $\square$

### 34.2. Source and proof status

Theorem 34.1 supplies the exact large-cap slope left open in §33.3 for the physical word and literal payoff of the same one-loop witness. The authored note is q61-poisson-exact-large-interval-slope-proof.txt. The ordinary proof is given above. Lean formalization of this theorem remains outstanding. [Meyerovitch and Young, arXiv:2603.21449v1, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 35. A reachable nonsemilinear closed threshold and a rank-four extension

**Theorem 35.1 (Reachable closed threshold and value-preserving rank-four extension).** Set $K=\mathbb Q(\sqrt2)$ and $\alpha=\sqrt2-1$. There is an explicit family of primitive Alice graphs indexed by $n,m\ge0$, with a prescribed Alice start, a fixed complete three-state Bob and a fixed finite alphabet of edge payoffs in $K$. Its literal offline value satisfies $V_{n,m}\in K$, $V_{n,m}\le0$, and $V_{n,m}\ge0$ exactly when $\{n\alpha\}\ge\{m\alpha\}$. The two phases are actual differences of conditional Bob scores reached from zero by legal prefixes. The threshold is nonsemilinear, even in the sense that no Presburger predicate in $(n,k,m,\ell)$ agrees with it on the promise $k=\lfloor n\alpha\rfloor$, $\ell=\lfloor m\alpha\rfloor$. Neither phase admits an independent finite summary for the comparison, even with the other phase supplied exactly. A single fixed controller realizes the comparison by zero-payoff returns and its zero-payoff return language over the physical edge letters, including the wrap choices, is nonregular.

For every primitive Alice graph and every Bob graph with complete support (including loops) on at least three states, one can adjoin a reachable two-coordinate rotation and its joint order test to Alice's graph. The augmented graph is primitive and preserves every optimized finite-horizon payoff at each old prescribed Alice start and with the Alice start free. In the adjoined component, tight walks from reachable scores that close in Alice control generate a projective displacement group of rational rank four in $K^2$. The new edges are strictly dominated in the finite-horizon maximization. The construction makes this rank property available throughout the family above while preserving its exact values.

*Proof.* For a legal Alice edge word $w=e_1\cdots e_t$, let $W(w)$ be the minimum total payoff over whole legal Bob walks of length $t$, with both Bob endpoints free. In the three-state complete case, put the payoffs of an Alice edge in the matrix $M_e$. The conditional ending scores evolve by $F_e(A)_j=\min_i(A_i+M_e[i,j])$, starting from $A=0$, and $W(w)$ is the minimum of the last vector. The minimum conditions on the actual last Bob edge, so successive Bob endpoints are compatible. Alice optimizes over legal words of the stated length.

For a shift $d=(d_1,d_2)$ set $d_0=0$ and $c_j=d_j-(d_1+d_2)/3$. For a closed rectangle $R=[l_1,u_1]\times[l_2,u_2]\subset[0,1]^2$ use the matrix
$$
M[i,j]=c_j+b[i,j],\qquad b=\begin{pmatrix}
0&u_1&u_2\\
-l_1&0&1\\
-l_2&1&0
\end{pmatrix}.
$$
The diagonal gives $F(A)_j\le A_j+c_j$, so the three-state mean cannot increase. Equality requires every diagonal bound to be attained. The four inequalities involving state $0$ give exactly $(x,y)=(A_1-A_0,A_2-A_0)\in R$, and the other two follow from $R\subset[0,1]^2$. At equality the coordinates shift by $d$. This is the rectangular instance of Corollary 23.8.

On either axis take the forward shifts $\alpha$ on $[0,1-\alpha]$ and $\alpha-1$ on $[1-\alpha,1]$, with the other axis unchanged and guarded by $[0,1]$. The two inverse shifts are $-\alpha$ on $[\alpha,1]$ and $1-\alpha$ on $[0,\alpha]$, respectively. A hold uses the whole square and zero shift. The test $C$ changes the hold's $b[1,2]$ to $0$. Its mean is preserved exactly on the square with $y\le x$, and it then fixes the scores. The all-zero matrix $Z$ resets the vector to its minimum in all coordinates and preserves its mean exactly for constant vectors. All of these template entries have absolute value at most $2$ and belong to $K$, since $|c_j|\le 2/3$ and $|b[i,j]|\le1$. All the corresponding physical Alice edges are legal whenever their endpoints fit.

Use a fixed controller with vertices $P,F,B$, a hold from $P$ to $F$, four forward loops and a hold at $F$, the test $F\to B$, four inverse loops at $B$, and $Z$ from $B$ to $P$. A move is tight when it preserves the mean. Starting at zero, every tight forward prefix with $n$ moves of the first axis and $m$ of the second has coordinates $(\{n\alpha\},\{m\alpha\})$. Indeed the tight wrap keeps the active coordinate in $[0,1]$ and advances it by $\alpha$ modulo $1$. After any positive number of advances the representative lies in $(0,1)$ by irrationality, and the tight wrap realizing it is always available. The two move counts can be chosen independently and holds realize each finite grid at a common horizon. The attained pairs are dense in the square.

Consider returns with an initial hold, first-axis advances then second-axis advances, the test, an inverse suffix, and $Z$. The payoff is the final mean, so zero requires every move to be tight. The test therefore requires $y\le x$. When the test passes, reversing the tight forward labels uses each inverse on its image guard, returns to zero and gives payoff zero. Now force the two counts by building a directed circuit of length $L=2(n+m)+2$ on distinct vertices with base $P$. Use $n$ first-axis slots, $m$ second-axis slots, $C$, $m$ inverse second-axis slots, $n$ inverse first-axis slots and $Z$, using both wrap labels in parallel at every move slot. Add a constant $-3$ loop at $P$. This makes Alice primitive and gives the same finite payoff alphabet for all counts, including zero.

Let $G$ be the maximum of $W(w)$ over full circuit words without the $-3$ loop. Each circuit ends in constant scores and adds exactly $W(w)$ to a constant input by translation equivariance. Thus $\theta=G/L\in[-2,0]$. From $P$ all complete blocks earn at most $\theta$ times their duration, and a remaining fragment of $r<L$ edges earns at most $2r$ above its starting score. Repeating a maximizing circuit and padding with the $-3$ loop gives a lower bound within $3L$ of $t\theta$ at horizon $t$. From another start a prefix of length less than $L$ reaches $P$ with constant scores after the reset. This only changes the two bounds by constants at fixed $n,m$. Consequently the limit at any old start and with a free Alice start is
$$
V_{n,m}=\frac1L\max_{w\ \mathrm{full\ circuit}}W(w).
$$
The maximum is a finite exact evaluator in $K$. It is zero precisely when the physically forced phases pass the weak test, by mean telescoping and the available inverse return. In particular equal phases occur exactly at $n=m$.

For nonsemilinearity take $m=1$. Every infinite residue progression in $n$ has a dense phase orbit and hits both strict sides of $\alpha$ arbitrarily late, whereas a unary Presburger set is ultimately periodic. On the floor promise, specialize also to $\ell=0$ and use Presburger quantifier elimination. Each affine comparison eventually stabilizes since $un+vk-w=(u+v\alpha)n-v\{n\alpha\}-w$ and the slope is nonzero for $(u,v)\ne(0,0)$. For a common modulus $h$ of the congruences, the remaining test depends only on $(n\bmod h,k\bmod h)$. Along $n=s+hq$, the variable $z=\{n\alpha/h\}$ is dense and $z\in[r/h,(r+1)/h)$ means $k\bmod h=r$ and $\{n\alpha\}=hz-r$. Both strict outcomes occur arbitrarily late in every residue cell.

Any finite summary identifies two distinct attained values of its phase. An attained value of the other phase strictly between them yields different outcomes while the summary and the other phase are identical. For the fixed controller, the specified return syntax is regular. If the exact zero-payoff return language were regular, its intersection with that syntax would have a semilinear Parikh image whose projection to the two forward counts is exactly the threshold set. The preceding nonsemilinearity rules this out. Direct quadratic arithmetic decides the displayed threshold for this family.

For the extension, choose a nonempty old closed Alice walk $s_0\xrightarrow{e_0}s_1\to\cdots\xrightarrow{e_{b-1}}s_0$. Add vertices $U_j$ projecting to $s_j$ for $0\le j<b$. Use an entry $s_0\to U_{1\bmod b}$ projecting to $e_0$, four forward choices, hold and test on each step $U_j\to U_{(j+1)\bmod b}$ projecting to $e_j$, and an exit $U_{b-1}\to s_0$ projecting to $e_{b-1}$. Entry and exit use $Z$. Keep all old edges. The augmented graph is strongly connected and the old closed lengths ensure period one. Map the Bob vertices onto three nonempty classes, lift the templates by the two endpoint classes, and subtract a common integer $T$ on every new edge. Use the same template fee on any parallel Bob copies. Choose $2-T<p_{\min}$ for the minimum old fee $p_{\min}$.

Each augmented Alice word projects to an old word of the same length and with the prescribed old start when there is one. Against every Bob walk its projected word gains at least $p_{\min}-(2-T)>0$ per new edge. Minimizing over the identical Bob walk set preserves this bound. Old Alice words remain available, proving equality of the finite-horizon optima and strict domination of each word using a new edge. A fixed old payoff alphabet allows a uniform $T$.

An old prefix reaches $s_0$ and the entry sets all scores equal. The subsequent three class scores follow the three-state recurrence at the common charge $-T$ because all ordered pairs of Bob states are present and every destination class has identical columns. The tight potential is the unweighted mean of the three class scores. Holds allow preparation of each attained pair at any $U_j$. One forward move followed by $b-1$ holds is closed in Alice control. Each branch has an attained interior guard witness. These walks realize $(\alpha,0),(\alpha-1,0),(0,\alpha),(0,\alpha-1)$ and generate $\mathbb Z[\alpha]^2$, of rational rank four. A nonzero $K$-linear form maps the rational span onto $K$, whose rational dimension exceeds that of a discrete subgroup of $\mathbb R$. The test still compares the literal differences. For the forced-circuit family use the $-3$ loop as the projected walk and take $T=6$. $\square$

The diagonal construction, coupled guards and dense preparations build on §§2–4, §8 and Corollary 23.8. The extension uses the domination argument of Theorem 29.2 with a recurrent projective gadget. Its rank is a property of reachable control walks in the full graph. Theorem 22.1 already has rank-four reachable preparations in its nine-state hard family. The extension transfers that theorem's exact-output and zero-equality hardness by value preservation, with $V>0$ for halting and $V=0$ for nonhalting. Theory #216 treats two-state clipping and uses substitution encodings beyond the count predicates and physical-word automata considered here. [Theory #68](https://github.com/the-omega-institute/trureturing-source-theories/pull/68) · [Theory #216](https://github.com/the-omega-institute/trureturing-source-theories/pull/216)

The companion gives the original derivation and the exact replay for score preparation, full circuit optima and pointwise domination. The independent audit checks the rank scope and source overlap. [Proof](../q61-primitive-weighted-reduction-20261202/proof.txt) · [Replay](../q61-primitive-weighted-reduction-20261202/replay.py) · [Independent audit](../q61-primitive-weighted-reduction-20261202/audit.txt)

## 36. The complete simple normal form at every horizon

**Theorem 36.1 (All-horizon complete simple reduction and violation-count repair).** A literal Q6.1 instance with two finite primitive directed multigraphs and explicit $\mathbb Q(\sqrt2)$-valued payoffs admits a polynomial-size reduction to two complete simple directed graphs with loops. Bob has both endpoints free, and Alice has a free terminal vertex and either a free or a prescribed initial vertex. With the corresponding start convention the reduction preserves the optimized payoff at every horizon, including zero. Optimizing Alice words and, against each such word, minimizing Bob words project exactly onto the original optimizing words, modulo the unscored predecessor choice. The payoff table adds at most two integer values. For any completed Alice word one can remove all added arcs, increasing its offline payoff by at least the number removed. For any original line-graph Alice word one can remove all added Bob arcs from a completed Bob word, decreasing that Bob word's cost by at least the number removed.

*Proof.* Take the directed line graph of each multigraph, with its actual edges as vertices and one arc $e\to f$ if $\operatorname{head}(e)=\operatorname{tail}(f)$. The $t$ target vertices of a $t$-arc path emit the original $t$ edges. Every original word lifts after choosing an entering predecessor at its start. Such predecessors exist by primitivity, and a prescribed Alice start $u$ uses one fixed predecessor with head $u$. Both terminal vertices stay free and Bob's predecessor is free. Charge the original payoff of the two target edges, so payoffs agree term by term for every pair of lifts. If the original graph has a common positive connection length $m$, the line-graph connection length $m+1$ is obtained by joining the first edge's head to the last edge's tail in $m$ steps and then traversing the last edge. The line graph is therefore primitive and simple.

Write $m_G,m_H$ for common positive connection lengths of the two line graphs. Choose an integer $C\ge1$ bounding all old absolute fees. First add each missing Bob arc at fee $M_G=(2m_G-1)C+1$ against every original line-graph Alice arc. Then add each missing Alice arc at fee $-M_H$, where $M_H=(2m_H-1)C'+1$ and $C'=M_G$ bounds the absolute fees on original Alice arcs against all completed Bob arcs. The latter fee is uniform over all Bob arcs.

For either player $X\in\{G,H\}$, split the completed word into consecutive blocks of length $m_X$ and a shorter suffix. In each full block containing added arcs choose an original block of the same length and with the same boundary vertices. In a shorter suffix containing added arcs choose an original path of that length from its initial vertex, using positive outdegree and the free terminal endpoint. This also covers a horizon shorter than one full block and preserves the player's start. A length-$a$ block with $k\ge1$ violations has a favorable payoff change of at least
$$
k(M_X+A_X)-2aA_X\ \ge\ k,\qquad
A_G=C,\quad A_H=C',\quad M_X+A_X=2m_X A_X+1.
$$
For Bob the old cost is at least $kM_G-(a-k)C$ and the replacement costs at most $aC$, with the original Alice word kept fixed. For Alice the old cost is at most $-kM_H+(a-k)C'$ and the replacement earns at least $-aC'$ simultaneously against every completed Bob word. The set of Bob walks is the same for both Alice words, so the latter lower bound survives the minimum. Summing over disjoint blocks proves the repair bounds. In particular every optimizing Alice word uses only original arcs and every minimizing Bob word against an original Alice word uses only original arcs. All original lifts remain available. The length-zero payoff is zero, and the original time normalization, finite-horizon values and both optimizing correspondences follow.

For the size bound, iterate Boolean matrix products until a positive power has all entries one. For a primitive simple graph on $N\ge2$ vertices Wielandt's bound is $(N-1)^2+1$, and $N=1$ uses length one. The line graphs have one vertex per original edge and the dense payoff table has polynomial size. In the explicit binary rational encoding of $a+b\sqrt2$, rounding up the maximum of $|a|+2|b|$ and $1$ suffices for $C$. Both penalties have polynomial bit length. $\square$

The repair bound forces $o(t)$ added Alice arcs along any sequence whose payoff divided by $t$ tends to the optimal limit. It gives $o(t)$ added Bob arcs whenever the cost excess above the inner minimum is $o(t)$ against original Alice words. An attaining purely periodic completed Alice path uses only original arcs because an added arc would have positive frequency. Its emission is a purely periodic attaining original path. Conversely, an original periodic path lifts periodically by choosing the preceding edge of its period when Alice starts freely. With a prescribed start the fixed predecessor gives at most one transient arc. The lift is periodic from time zero exactly when that predecessor is the last edge of the period.

For either Alice start convention the limiting real value exists. Writing $A_t$ for the free-start maximum, fix an optimal length-$t$ Alice word and repeat it with length-$h$ primitive connectors, adding a length-$h$ initial connector if the start is prescribed. The minimum Bob payoff of a legal concatenation is at least the sum of the block minima, since restricting any Bob walk to a block gives an admissible walk there. With original fees bounded by $C$, the normalized liminf from either start is at least $(A_t-hC)/(t+h)$. Taking $t$ along a free-start limsup subsequence proves existence and agreement. Equality at all horizons preserves this value, its strict and weak comparisons to a price and its $K$-membership.

The earlier register-based reduction already gives the free-start limiting equivalence to the complete simple class. Here the line graphs retain both players' physical edge identities and the penalty repair preserves the free-endpoint scalar optima at the original horizons, including with a prescribed Alice start. The periodic correspondence concerns attainment by individual Alice words. [Earlier finite-horizon reduction](https://github.com/the-omega-institute/trureturing/blob/7195c927c96a211004d2b74dc3ff5635aa2ead0b/Blueprint/D5/S3/Combinatorics/Graph/Walks/MeyerovitchYoungQ61Complete.md#L9-L25)

The general normal form allows the vertex counts and penalties to depend on the input. In Theorem 22.1 one may retain the original complete nine-state Bob and complete only Alice. Alice's old support is complete, so her line graph always connects at length two. A single bound $C_0$ on the compiler's fixed alphabet gives the same added Alice fee $-(3C_0+1)$ for the whole hard family. Exact-output, strict positivity and zero-equality hardness therefore persist for both-complete simple graphs with nine Bob states, a fixed alphabet and the promise $V\in K$. Unrestricted field membership remains open. [Theory #68](https://github.com/the-omega-institute/trureturing-source-theories/pull/68)

Meyerovitch and Young give the edge-word convention, the offline formula and the exact-length connector fact. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Lemma 4.3](https://arxiv.org/html/2603.21449v1#S4.Thmlemma3) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [Proof](../q61-complete-simple-finite-reduction-20261202/proof.txt) · [Independent audit and exact enumeration](../q61-complete-simple-finite-reduction-20261202/audit.txt)

## 追加锚（本行以下为增补区）

## 37. Duration-aware reset cycles and logarithmic return gains

**Theorem 37.1 (One-sided duration cutoff for simple reset cycles).** In the literal offline Q6.1 game on primitive graphs over $K=\mathbb Q(\sqrt2)$, use a deterministic marking rule with $N<\infty$ reset profiles recording the Alice vertex, normalized Bob scores in $K$, and any reset control. A return executes a legal Alice word to the next mark, with gain $g$ and physical duration $L\ge1$ including the reset edge. Assume $V\ge\lambda$ for a realized baseline $\lambda\in K$. Suppose that for each $\epsilon>0$ there is a uniform $B_\epsilon\ge0$ with $g-\lambda L\le\epsilon L+B_\epsilon$ for returns and both boundary pieces, including a word with no mark. Then $V=\max(\lambda,S)$ where $S$ is the supremum of actual cycle rates $\sum g/\sum L$. If $V>\lambda$, a simple reset cycle attains it. In either case $V\in K$.

For any certified rate $\lambda<r\le V$, set $\delta=r-\lambda$. A simple cycle of $h$ returns with rate at least $r$ has total duration $T\le 2hB_{\delta/2}/\delta$. If returns satisfy the explicit bound $g-\lambda L\le C L^\eta$, $0\le\eta<1$, then $T\le h(C/\delta)^{1/(1-\eta)}$. Retain equality at the cutoff. Repetition of an attaining loop can give arbitrarily long closed reset walks of the same rate.

*Proof.* A matching profile makes gains additive. Repeating a closed reference trajectory yields its rate from the physical start by min-plus nonexpansiveness, with a fixed connector if needed. Erasing cycles from a physical word leaves at most $N-1$ returns and two boundary pieces. Every erased cycle has rate at most $S$, and the remaining excess above $\max(\lambda,S)$ is at most $\epsilon n+(N+1)B_\epsilon$ at horizon $n$. Every closed-walk rate is a duration-weighted average of simple-cycle rates. On a simple cycle, summing the tail estimate at $\epsilon=\delta/2$ gives the first bound, and Jensen gives the second. The number of actual returns of bounded duration is finite. Beyond the inclusive cutoff with $h$ replaced by $N$, the upper rate for simple cycles is uniformly below $r$. This gives strict-branch attainment and, with an effective cutoff and reset rule, exact finite search. $\square$

For each nonempty return pair $P,Q$, use $E_t(P,Q)=\sup_{P\to Q}(g-tL)$. At $t>\lambda$ the tail makes each envelope an attained, locally finite maximum of affine functions with slopes $-L$. The maximum sum of these envelopes around simple profile cycles is positive exactly when some actual cycle rate exceeds $t$. Above $\lambda$ its zero, if present, is $V$. At $t=\lambda$ a fixed-price envelope can be infinite. Even when finite and attained, its maximizers and their durations can agree across games with distinct values, as the two clipping instances in proof §3 show. For complete two-state clipping, exact tests of finite reset-free blocks give strict-branch computation when $V>U$, where $U$ is reset-free pressure. At $V=U$ field membership depends on $U$.

**Theorem 37.2 (A three-loop game with unbounded logarithmic excess).** Let $\theta=\sqrt2-1$, $r=1/3$, and $u=\theta+r$. Alice has one vertex $A$ with loops $+,-,b$, and Bob has two vertices with all four edges. For parameters $(D,a,[l,v])$ use payoff matrix
$$
M=\begin{pmatrix} f_0 & f_0+1/2-l\\ f_1+v-1/2 & f_1\end{pmatrix},
\qquad f_0=a+D/2,\qquad f_1=a-D/2.
$$
The three parameter triples are $(\theta,0,[0,1])$, $(\theta-1,0,[0,1])$, and $(\theta,1,[\theta,u])$. The reset-free pressure is $U=1/3$, with uniform $O(\log(2+L))$ upper tails for returns and boundary pieces. There are actual closed returns at $(A,0)$ with centered gain $g-L/3=\Theta(\log L)$ along unbounded durations. In particular $E_{1/3}((A,0),(A,0))=+\infty$. The offline value is $(3-\sqrt2)/2$, attained at every physical horizon by repeating $b$ from the zero score vector.

*Proof.* For phase $z=a_0-a_1+1/2$ and mean score $m$, the column minima clip $z+D$ to $z'\in[l,v]$ and give mean increment $a-|z+D-z'|/2$. Mark only strict clipping. Each unreset step advances the circle by $\theta$, and $b$ earns one on the literal guard $[0,1/3]$. Pell denominator blocks differ from the interval count $L/3$ by $O(\log(2+L))$ uniformly, with the endpoint convention and a final reset affecting the bound by $O(1)$. Starting at $z=0$, use blocks of lengths $q_{8k+2}$ in decreasing order for $k=J-1,\ldots,0$. Each block contributes exactly $1/3$ centered gain by the forward grid shift estimate in proof §5. The final $-$ strictly resets to zero at bounded cost. The block count $J$ is comparable to $\log L$, and one initial $-$ reaches zero from the physical phase $1/2$. With $v_* = 1-\theta/2$ every step's mean gain is at most $v_*+(z'-z)/2$, with equality on $b$. Subtracting the free Bob terminal correction $|z-1/2|/2$ gives the bound $nv_*$, attained by $b^n$ since its terminal phase is $u>1/2$. $\square$

The unreset excess excludes a bounded potential at $1/3$. It also excludes a finite constant-weight graph approximating the exact unreset optimum at every horizon with bounded additive error. For variable physical block durations, each cycle mean uses total reward divided by elapsed duration. Cycle erasure gives the upper estimate for whole arrows, and bounded physical blocks allow a bounded allowance for the last partial block. A lower estimate at all large horizons by truncating a realizable critical cycle uses unit steps or legal physical block prefixes. With indivisible arrows, a duration-two loop can omit odd horizons. Even when all horizons are feasible, disjoint branches paying one per step on duration-two arrows and zero on unit arrows can have alternating optimal rates. For the bounded-error obstruction, full repetitions suffice along a subsequence to force the largest reachable cycle mean to be $1/3$, and the upper estimate then contradicts the growing excess.

Unconditional positive-length rank-one min-plus word markers give finite profiles and allow a long avoiding word to be closed into a return with only bounded changes to gain and duration. The appendix also gives an affine upper certificate checked in a common score gauge on literal branch guards imposing both patch conditions, with a separate lower certificate from executable paths. The cutoff extends the common-toll cap-return analysis of §16 and uses the connector and physical score conventions of §§29 and 35–36. General Q6.1 field membership remains open. [Theory #229](https://github.com/the-omega-institute/trureturing-source-theories/pull/229) · [Theory #216](https://github.com/the-omega-institute/trureturing-source-theories/pull/216)

Meyerovitch and Young's finite-horizon formula immediately before (6) gives both players free endpoints, with Bob ranging over walks in $G$. Equation (6) gives the normalized limit. A prescribed Alice start is an extension. The proof gives the full derivation. The audit replays 1,092 Alice words against 111,972 Bob walks through horizon six and separately verifies a 5,747-step closed Pell return with positive centered gain. [Meyerovitch–Young v1, §4](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [Proof](../q61-return-duration-cutoff-20261202/proof.txt) · [Independent audit](../q61-return-duration-cutoff-20261202/audit.txt)

## 追加锚（本行以下为增补区）
