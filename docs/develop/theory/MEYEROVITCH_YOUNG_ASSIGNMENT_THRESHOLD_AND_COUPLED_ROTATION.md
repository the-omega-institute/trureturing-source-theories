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
