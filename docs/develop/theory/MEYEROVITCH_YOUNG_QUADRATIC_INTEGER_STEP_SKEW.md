# Closed assignment thresholds for quadratic integer-step skew translations

> This companion uses the generic-v1 atomizer. Published entries are append-only. Corrections and extensions follow the final append anchor.

## 1. The closed step model

The offline game of Meyerovitch and Young maximizes over Alice's walks and minimizes over Bob's responses with both Bob endpoints free. Theorem 3.1 of the earlier Theory companion decides closed phase control when the skew step has rational nonintegral mean. The integer steps of arbitrary mean require two decisions. One uses uniform hitting in the square. The other uses an affine change of coordinates and uniform hitting on finite unions of circles. Both decisions retain the literal point at a prescribed start. [Earlier Theory companion at PR #134](https://github.com/the-omega-institute/trureturing-source-theories/blob/7e0f4505384b57908dadfa612fead98fcbf9d091/docs/develop/theory/MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md)

Put $K=\mathbb Q(\sqrt2)$ and $\mathbb T=\mathbb R/\mathbb Z$. Write $[x]$ for the residue class and $\{x\}$ for the representative in $[0,1)$. Take irrational $\alpha,\beta\in K\cap(0,1)$ and a finite integer-valued step function $f$ on $\mathbb T$ with cuts in $K$, including $0$ as a partition endpoint. Put $R[x]=[x+\alpha]$ and $\mu=\int_{\mathbb T}f\,dx$. Its closed square relation on $D=[0,1]^2$ uses the following branches. For each open partition interval $I$ of value $j_I$ and each pair of integers $a,b$, use the closure of $I$ in the literal interval $[0,1]$ in

$$
p=(x,y)\longmapsto p+\Delta,\qquad
\Delta=(\alpha-a,\beta j_I-b),\qquad
x\in\overline I,\quad p,p+\Delta\in D.                         \tag{1}
$$

Retain each nonempty branch with its own tag. There are finitely many. Interior cuts carry both side values. At the $x$ seam the left and right side values are attached to the literal inputs $1$ and $0$ respectively. At a wrapped output both lifts are available when allowed by (1). At an interior cut that is also a wrap point, the side value and wrap integers are chosen subject to (1).

A finite directed graph supplies the control phases. Each edge has a closed $K$-polyhedral guard within its tagged branch domain and uses the branch's literal displacement. A path must use the same literal square point and phase at each join. The full relation uses all branches of (1) without control. We say a controlled path survives if it has infinitely many steps.

**Theorem 1.1 (Free and prescribed starts).** For every input of the stated form, survival is decidable both with freely chosen phase and real point in $D$, and with a prescribed phase and prescribed literal point in $D\cap K^2$. A free-start yes instance has a start in $K^2$. Each no instance admits a finite infeasible horizon with the corresponding start condition. All guard dimensions and all branch and lift choices in (1) are included.

**Proof.** The cut test in Theorem 2.1 exhausts the possibilities for $f$. Theorems 4.1 and 5.1 give the algorithms in the two cases. To see the finite infeasible horizon assertion, enumerate composable words of $N$ tagged edges and pull back every guard and square condition by the prefix translations. This gives finitely many weak affine inequalities over $K$ for each word. For a prescribed start, enumerate only words from the specified phase and pin the literal point by equations. Exact linear elimination decides real feasibility, including lower-dimensional cases. If every horizon is feasible, finite branching gives an infinite edge sequence with all prefixes feasible. Their sets of admissible starts are nested nonempty compact subsets of $D$ and have common intersection. Thus a failed survival test can always be followed by a terminating search for an infeasible horizon.

## 2. The cut-class criterion

For a genuine jump at $c$, including a jump across $0$, write $J(c)=f(c+)-f(c-)$. Group the jumps by $c\sim c'$ if $c-c'\in\mathbb Z+\mathbb Z\alpha$. Expanding $c-c'$ in the rational basis $(1,\alpha)$ decides this relation and gives the offset in each class.

**Theorem 2.1 (Haar or affine conjugacy).** If some class has nonzero total jump, every stationary law on the full closed branch paths has Haar one-time torus marginal. If every class has total jump zero, one can construct a periodic piecewise $K$-affine function $g$ with finitely many cuts in $K$ such that

$$
f(x)=\mu+g(x)-g(Rx)                                           \tag{2}
$$

off a finite set. In the latter case $z=[y+\beta g(x)]$ conjugates the torus update away from the exceptional $x$ values to translation by $(\alpha,\beta\mu)$. There are stationary full closed branch laws with non-Haar torus marginal.

**Proof.** Write $F_q(x)=\sum_{r=0}^{q-1} f(R^r x)$. Choose $D_0\ge1$ integral with the cuts and $\alpha$ in $D_0^{-1}\mathbb Z[\sqrt2]$. For any two distinct translated cut residues $c-r\alpha$ and $c'-s\alpha$ with $0\le r,s<q$, a difference lift of absolute value at most $1/2$ has nonzero quadratic norm of absolute value at least $D_0^{-2}$. The integer subtracted in taking that lift is $O(q)$, so the conjugate has absolute value at most a computable constant times $q$. Hence distinct translated cuts have circular separation at least $\kappa/q$ for an effective $\kappa>0$.

In a class with total $J_*\ne0$, write the cuts as $c_*+n\alpha$ modulo one, with $n$ ranging over a finite set of integers. Each index from $n_{\max}-q+1$ to $n_{\min}$ gives a translated point receiving every jump of this class, and no other class contributes there. There are $q-(n_{\max}-n_{\min})$ such points for sufficiently large $q$. Each is a jump of $F_q$ by $J_*$, so at least one adjacent open interval has $F_q\ne L$ for any fixed $L\in\mathbb R$. Each interval accounts for at most two selected jumps. The separation bound shows, uniformly in $L$ and all sufficiently large $q$, that

$$
\operatorname{Leb}\{x:F_q(x)\ne L\}\ \ge\ \kappa/4.              \tag{3}
$$

Let $a_j/q_j$ be the continued-fraction convergents of $\alpha$ and set $\delta_j=q_j\alpha-a_j$. The usual convergent inequality pairs the first $q_j$ orbit points with a shifted $q_j$-grid at circular distances less than $1/q_j$. The grid counts each step interval with bounded error, and the pairing can change interval membership only for a bounded number of grid points per endpoint. Thus $F_{q_j}-q_j\mu$ is uniformly bounded off the translated cuts. Since $\mu\in K$, write $\mu=m+n\alpha$ and $\beta\mu=u+v\alpha$ with $m,n,u,v\in\mathbb Q$. The quantities $D_j(x)=F_{q_j}(x)-m q_j-n a_j$ belong to a fixed rational lattice and are uniformly bounded, since $D_j=F_{q_j}-q_j\mu+n\delta_j$. They therefore range over a finite set. For a fixed $k\in\mathbb Z\setminus\{0\}$ the exact phase identity is

$$
k\beta F_{q_j}(x)=k\bigl(u q_j+v a_j+\beta D_j(x)\bigr)
                  +k(v-\beta n)\delta_j.                     \tag{4}
$$

Modulo one the rational part $k(uq_j+v a_j)$ ranges over a finite set. Each $k\beta D$ with $D$ a nonzero possible value of $D_j$ is irrational. The first term in (4) is consequently a uniformly positive distance from the integers on $\{D_j\ne0\}$. The last term tends uniformly to zero. By (3) with $L=mq_j+n a_j$, the phases $e^{2\pi i k\beta F_{q_j}}$ fail to converge to $1$ in probability.

In any stationary full branch law the $x$ marginal is invariant under irrational rotation and hence is Lebesgue. Its null cut set can be dropped in the invariance equation, and literal seam lifts project to the same torus coordinate. If $\nu_x$ is the conditional torus law in the $y$ coordinate, put $h_k(x)=\int e^{2\pi i k y}\,d\nu_x(y)$. Stationarity gives $h_k(Rx)=e^{2\pi i k\beta f(x)}h_k(x)$. Ergodicity makes $|h_k|$ constant. A positive constant would allow normalization to modulus one, after which iteration makes the phase in (4) equal to $h_k(x+q_j\alpha)\overline{h_k(x)}$ almost everywhere. Continuity of translation in $L^2(\mathbb T)$ makes this ratio converge to $1$, contrary to (3)–(4). All nonzero vertical coefficients vanish, which gives Haar.

If every class sum is zero, for each class extend its jump sequence $J_n$ by zero and put $d_n=\sum_{\ell\ge n}J_\ell$. This sequence is finitely supported and $d_n-d_{n+1}=J_n$. Prescribe jumps $d_n$ at $c_*+n\alpha$ in all classes and slope $s=-\sum_{\text{classes},n}d_n$ between these points. The continuous increment and sum of the jumps cancel around the circle. Fixing one initial one-sided value in $K$ gives the periodic piecewise $K$-affine $g$. The slope of $g-g\circ R$ is zero on the open pieces and its jumps are exactly $J_n$. The remaining constant in (2) is its required value $\mu$ by integration. The slope and the jumps of $g$ are integers, so $g(x)-g(Rx)\in -s\alpha+\mathbb Z$ on the open pieces. In particular, $\mu\in\mathbb Z+\mathbb Z\alpha$ in this case.

Substitution proves the conjugacy. Write $\beta\mu=a_0+b_0\alpha$ with rational $a_0,b_0$ and $b_0=B/C$ in lowest terms with $C>0$. Choose integers $P,Q$ with $-BQ-CP=1$ and put

$$
U=\begin{pmatrix}-B&C\\ P&Q\end{pmatrix},\qquad
(A,t)=U(x,z)\pmod1,\qquad
(r,\eta)=(Ca_0,Qa_0-\alpha/C).                                \tag{5}
$$

Translation in $(A,t)$ has increments $r$ and $\eta$. Let $d$ be the order of $[r]$ in $\mathbb T$, including $d=1$ if $r$ is integral. Each union $A\in\{[c+jr]:0\le j<d\}$ carries the invariant probability with equal mass on its circles and Haar in $t$. The inverse formula $[x]=[QA-Ct]$ has degree $-C$ on each circle. The $x$ marginal is Haar, so all times avoid the exceptional $x$ residues almost surely. Applying the inverse of the change of coordinates and selecting half-open representatives gives a stationary full closed branch law. Its torus marginal is supported on finitely many affine segments up to a null set and is non-Haar.

The mean alone cannot decide the cut test. For example, the two values $1,-1$ on the two open halves of the circle give mean zero. The jumps lie at $0$ and $1/2$ in different classes and have nonzero totals. Theorem 2.1 therefore gives the Haar case at a mean in $\mathbb Z+\mathbb Z\alpha$.

## 3. A finite certificate for a recurrent factor language

Let $S$ be a finite set of control states. A letter describes a relation on $S$, possibly retaining distinct edge tags, and acts on a subset $X\subseteq S$ by taking all reachable targets. Write $Xw$ for the result of reading $w$ and use the full powerset $\mathcal Q=2^S$. For a collection $C$ of subsets let $Cw=\{Xw:X\in C\}$. All letter actions preserve inclusion and fix $\varnothing$. Thus $Sw\ne\varnothing$ exactly when $|\mathcal Q w|\ge2$. This is a cardinality of a collection of subsets.

**Lemma 3.1 (Disjoint returns).** Suppose a nonempty factor language comes from infinite sequences on which every factor occurs with bounded gaps, with the same language on every sequence. Assume finite factor lists and a bound $H$ on the wait to the next start of a given factor $u$ can be computed. Acceptance of every factor from $S$ is decidable. A positive certificate is a nonempty factor $u$ of length $h$, a return bound $H$ for $u$, and the finite tests

$$
C=\mathcal Q u,\qquad |C|\ge2,\qquad
Cvu=C\quad\text{for every factor }uvu\text{ with }|v|\le H.     \tag{6}
$$

On a sequence beginning with this $u$, any specified subset $X$ with $Xu\ne\varnothing$ has a compatible infinite continuation starting from $X$.

**Proof.** If every factor is accepted, choose $u$ with minimum image cardinality among nonempty factors. Each $\mathcal Q(uvu)$ is contained in $\mathcal Q u$ because the word ends in $u$, and minimality gives equality. For sufficiency choose successive disjoint occurrences of $u$, waiting at most $H$ positions after the end of the preceding occurrence. The suffix $vu$ between the two end positions maps $C$ onto itself by (6). It permutes this finite collection and fixes the empty subset. A nonempty state of $C$ therefore stays nonempty at every return, and at every intermediate step by absorption of the empty state. This applies to $Xu$ for every specified $X$ with $Xu\ne\varnothing$. Finite branching gives a compatible infinite walk. Taking $X=S$ at an occurrence of $u$, recurrence puts every factor arbitrarily far along this walk's letter sequence, so every factor is accepted. Dovetail the search for a rejected factor with the finite tests (6) for successive $u$. One search terminates. The return tests use lengths at most $2h+H$.

## 4. The Haar case and literal starts

**Theorem 4.1 (Uniform hitting and the prescribed start test).** Under the nonzero cut-class condition of Theorem 2.1, the free-start question reduces to acceptance of a computable recurrent factor language. If it has a positive certificate $u$ as in (6), there is an effectively chosen witnessing open box $B$ and a uniform hitting bound $H$ for $B$. A prescribed literal start survives exactly when a legal prefix enters $B$ by time $H$ in a phase from which $u$ is readable.

**Proof.** The full path space, with literal points and branch tags, is compact and the shift is continuous. Any subsequential weak limit of averages of point masses on successive shifts is invariant by telescoping. For a full path avoiding an open box $B$ with closure in the interior of $D$, such a limit has its torus marginal supported outside the projection of $B$. That contradicts Theorem 2.1, since the projection of $B$ has positive Haar measure. There is a uniform finite bound on the first entry time, by compactness of the closed avoidance conditions. For a box with endpoints in $K$, enumerate horizons and all full branch words at each horizon. At each input, and at the last output, the complement of $B$ in $D$ is a union of four weak halfspaces intersected with $D$. Pull back the choices by prefix translations and use exact $K$-linear feasibility. The first horizon at which all avoiding words are infeasible supplies $H$.

Take the lines of the square sides, all branch boundaries and all nonconstant guard rows. Evaluate constant rows separately. A full orbit is generic if it never meets these lines. The points from which some full path meets a listed line lie in the countable union of its pullbacks by finite branch histories. The complement is dense in every open cell. At a generic point the full branch is unique and the enabled tagged edges are constant on its open cell. Use their set as the letter.

For a length-$h$ word, enumerate full branch itineraries and pull back the lines at times $0,\ldots,h$, including the last output. Test the full-dimensional open cells by strict affine feasibility over $K$. Their letters give exactly the generic factors because each nonempty open cell contains a generic start. A factor $u$ has a witnessing open box $B$ with $K$ endpoints and closure strictly inside such a cell. The full branch itinerary and enabled edges through $u$ agree at every point in $B$. The bound for hitting $B$ applies to every full path and at every time, so each generic orbit has the same factor language and the hypotheses of Lemma 3.1 hold. A rejected factor rules out every permitted infinite path, since such a path would eventually enter its box. A positive certificate gives a permitted path on a generic orbit.

Use the return bound for the particular box $B$ in (6). If the generic language is accepted, the proof of Lemma 3.1 gives a certificate with this bound. For the prescribed-start assertion, sufficiency can be checked at the box entrance. Let a legal prefix end at the literal point $p\in B$ in phase $s$, with $\{s\}u\ne\varnothing$. Approximate $p$ by generic points of $B$. From each of them Lemma 3.1 gives an infinite permitted continuation starting in $s$, since the word in $B$ is $u$. Take a limit along a subsequence of these paths in the compact permitted path space. The weak guard inequalities, tagged translations and literal joins pass to the limit. Its initial point and phase are $(p,s)$, so concatenate at the entrance to $B$. The chosen finite traversal used to test readability can end in a dead phase. The join uses the entry phase before that traversal. Necessity follows by applying the hitting bound to any infinite permitted path and reading its next $h$ edges. Enumerate all permitted words of length $i+h$ for $0\le i\le H$ with entry into $B$ at time $i$, retaining the prescribed literal start. This is a finite exact test.

Taking a $K$ point in $B$ and any phase that can read $u$ gives a $K$ start for a surviving free instance. The bounded entrance test also applies if a phase is prescribed and the initial point ranges over a supplied closed $K$-polyhedron. For each word the guard and entry tests are jointly affine in the literal start, with strict box inequalities and weak guard inequalities. Linear elimination with strict inequalities decides feasibility and supplies a $K$ witness.

## 5. The affine case and literal starts

**Theorem 5.1 (Decision on the invariant circles).** Under the zero cut-class condition of Theorem 2.1, survival from a free start is equivalent to a finite certificate at some fibre parameter $c\in K$. At a prescribed literal start in $K^2$, one can compute the finite exceptional prefix choices and decide survival on the resulting fixed fibres.

**Proof.** Take a finite set $E_x$ of exceptional $x$ residues containing $0$, the $f$ and $g$ cuts, and their needed rotation preimages for (2) and the coordinate formulas. Every full path satisfies $[x_i]=[x_0+i\alpha]$, so each exceptional residue can be visited at most once. Any infinite physical path therefore has a tail on which (5) applies at inputs and outputs. Parameterize a fibre by $c,t\in[0,1)$ and $j\in\{0,\ldots,d-1\}$ with $A=[c+jr]$. Its base update is

$$
(j,t)\longmapsto (j+1\bmod d,\{t+\eta\}).                       \tag{7}
$$

A fibre may have several names $c$, which is harmless for the searches. At every cyclic phase the map $t\mapsto[x]=[QA-Ct]$ has degree $-C\ne0$ and meets the exceptional residues only at finitely many points.

To code a step, compute the half-open representatives of $(x,z)=U^{-1}(A,t)$ and $y_0=\{z-\beta g(x)\}$. The unique literal $x$ is in $(0,1)$ away from $E_x$. Use two $y$ lift bits. Bit $0$ gives $y=y_0$. Bit $1$ is valid exactly at $y_0=0$ and gives $y=1$. Use the pairs of control phase and bit as the finite set $S$. A letter contains each tagged edge between allowed source and target states for which the source satisfies its guard and the source plus its original displacement equals the lifted target point in the square. The same target bit is required as the next source bit. Thus equality of the physical intermediate square points is part of the coding.

Here are the finite tests for this letter. Choose the integer wraps for $A,x,z,y_0,t+\eta$ at the relevant endpoints and the open pieces of $g$. On each of these cases the formulas for source and target are $K$-affine in $(c,t)$. All wrap integers have finite ranges by boundedness of $c,t$ and the finite list of formulas. Include tests for chart membership, exceptional $x$ residues, both lift conditions, every guard row and both coordinates of the displacement equality. The signs of the resulting finite list of affine forms per cyclic phase determine the letter, with the designated strict and weak comparisons. At each fixed $c$, remove the chart endpoints and the isolated $t$ roots of these tests. A form constant in $t$ keeps its sign, including zero on an entire interval. This rule retains a full fibre arc on a guard support or a physical seam.

At every fixed real $c$, the removed points in each phase are finite. Since $d\eta$ is irrational, each removed pair $(j,t)$ occurs at most once on any forward trajectory of (7). Every trajectory therefore has a generic tail that avoids these points. Every nonempty open interval in a circle contains generic starts because the excluded pullbacks are countable.

For any finite length, pull the tests back by (7), including the wrap tests. The generic factors are the words on nonempty open $t$ intervals, over all starting phases. Every witnessing interval is hit within a bounded time from every position on that fibre. Wait for its phase, then use the irrational rotation by $d\eta$. The backward translates of the interval cover the return circle and have a finite subcover. When $c\in K$, exact endpoint comparisons compute such a cover and the factor lists. A surviving physical tail gives a compatible generic orbit and hence accepts every factor on its fibre. Conversely, acceptance gives compatible paths of every finite length along a chosen generic orbit. Finite branching supplies an infinite walk, which reconstructs a literal physical path by the tagged edge and lift equations.

For the free decision, suppose some fibre survives. If its parameter lies outside $K$, fix a finite length bound $N$ and pull back all letter tests through that length. A row depending on $t$ has a root of the form $t=u_0 c+v_0$ with $u_0,v_0\in K$. Distinct root functions cross only at a $K$ parameter. Coincident functions are grouped, and the chart endpoints are included in the order tests. A nonconstant row independent of $t$ changes sign only at a $K$ root. Structural zeros stay zero. It follows that the exact list of generic factors through length $N$ is locally constant at every $c$ outside $K$.

Choose a minimum-image factor $u$ at the surviving fibre and an open interval whose closure is strictly inside one cell witnessing it, with endpoints in $K$. The interval in that cyclic phase still witnesses $u$ on a neighborhood of the parameter. Its covering bound $H$ depends only on the interval and the common rotation and phase increments, so it works throughout this neighborhood. Shrink the neighborhood using $N=2|u|+H$. The certificate (6) then holds at nearby parameters, including a parameter in $K$. Parameters in $K$ where a persistent guard or lift equality occurs are tested directly. To produce a literal $K$ start, fix a common denominator $D_c$ for the removed $t$ residues and $\eta$ in $D_c^{-1}\mathbb Z[\sqrt2]$. A rational $t=1/p$ for any prime $p$ not dividing $D_c$ avoids every pulled-back cut, including the $t$ seam. Every pulled-back residue is in that lattice modulo one. The inverse formulas and the physical walk along this generic orbit then give a start in $K^2$.

Dovetail the search over $K$ parameters for a positive certificate with the search for a globally infeasible horizon in the literal system. The latter uses the compactness argument in Theorem 1.1. One search terminates. Each tested $K$ fibre can be decided by Lemma 3.1 or the bound below.

Now specify a literal phase and point $(x_0,y_0)\in K^2$. For each $e\in E_x$, expand $e-x_0$ in $(1,\alpha)$ to solve

$$
e-x_0=m+n\alpha,\qquad m,n\in\mathbb Z,\quad n\ge0.             \tag{8}
$$

There is at most one solution per $e$. Enumerate all original physical paths to time $N_x$, one past the last such hit, taking $N_x=0$ if there are none. Each surviving endpoint has specified literal coordinates in $K^2$. From each endpoint form $(A,t_0)$ by (5), take $c=\{A\}$ and start (7) at phase zero. Both the fibre and the transformed future orbit are determined by this endpoint. For every removed point $b$ of cyclic phase $j$, expand $b-t_0$ in $(1,\eta)$ to solve

$$
b-t_0=\ell+k\eta,\qquad
\ell,k\in\mathbb Z,\quad k\ge0,\quad k\equiv j\pmod d.           \tag{9}
$$

Advance the original physical paths to one past the last such hit, or advance zero steps if there is none. This keeps every exceptional branch and literal lift and supplies the actual reachable subset of phase and lift states at its own generic handoff. If the subset is empty, this candidate fails. At a rejected fibre, recurrence places a rejected factor along the very same generic suffix, killing every reachable subset. At an accepted fibre, propagate the actual subset through the end of the first occurrence of a certified $u$. If the resulting subset is empty the candidate fails. Otherwise it is a nonempty member of $C$ in (6), whose bounded returns preserve it among the nonempty states of $C$. The infinite compatible walk from Lemma 3.1 thus extends an actual finite path from the prescribed start. Checking every candidate completes the decision.

**Proposition 5.2 (A finite length bound at a fixed algebraic fibre).** At $c\in K$ there is a computable integer $A_c\ge1$ such that every length-$h$ generic factor starts within $H(h)=A_c(h+1)$ positions of any requested position on a generic orbit. With $m=|\mathcal Q|$ one can decide the fibre using factors of length at most $(2+2A_c)^{m-1}$.

**Proof.** Fix an integer $D_c$ with all one-step removed endpoints, $\eta$ and $1$ in $D_c^{-1}\mathbb Z[\sqrt2]$. Choose a rational bound $L\ge1$ for the real and conjugate absolute values of those representatives. A length-$h$ cell has endpoints obtained by reducing $e-i\eta$ for $0\le i<h$ and including the chart endpoints $0,1$. Each conjugate has absolute value at most $2Lh+1$. The norm of a difference of distinct endpoints has absolute value at least $D_c^{-2}$. Counting coincident endpoints once gives a lower bound $\big((4L+2)D_c^2(h+1)\big)^{-1}$ on each positive interval length. When no interior endpoints occur, the open chart has length one.

For the irrational increment $\vartheta=\{d\eta\}$, choose an integer $D_\vartheta$ with $D_\vartheta\vartheta\in\mathbb Z[\sqrt2]$. The same norm bound gives $|\vartheta-p/q|\ge c_\vartheta/q^2$ whenever $|\vartheta-p/q|\le1$, where one can take $c_\vartheta=1/(D_\vartheta^2 L_\vartheta)$ and rational $L_\vartheta\ge |\vartheta'|+|\vartheta|+1$. The convergent upper bound gives $q_{\mathrm{next}}\le q/c_\vartheta$. At a convergent denominator $q$, the first $q$ iterates are within $1/q$ of a shifted $q$-grid and meet any interval of length greater than $3/q$. Use the first convergent denominator $q>4/\ell$ for an interval of length $\ell$. Including the wait for its cyclic phase gives a hitting bound of at most $d-1+d(q-1)$, with $q\le4/(c_\vartheta\ell)$. One may take $A_c$ to be the ceiling of $d-1+4d(4L+2)D_c^2/c_\vartheta$.

Start at any one-letter factor $u$. If its image is the sink alone, it is rejected. Otherwise test all factors $uvu$ in (6) with $H(|u|)$. If one produces a smaller image, replace $u$ by that factor. If there is no decrease, the inclusions $\mathcal Q(uvu)\subseteq\mathcal Q u$ give the positive certificate. Every replacement strictly decreases the image size and increases the length by at most a factor $2+2A_c$. At a stage with image size at least two, the number of previous decreases is at most $m-2$. Thus the bound covers every inspected factor, including the final return tests. The constants depend on the given fibre. The search for a surviving fibre above uses no bound on its parameter height.

## 6. Transfer to the primitive offline game

**Theorem 6.1 (The mean-assignment bound).** Every controller of Theorem 1.1 whose guards are given by closed bounds on $z_j-z_i$, with $z=(0,x,y)$, has a primitive game realization over $K$ with complete three-state Bob. The game uses physical zero initial costs and the offline minimum over Bob walks with both endpoints free. For the realization the free-start survival decision is equivalent to equality at a computable mean-assignment upper bound $\lambda$. In the equality case the exact value is $\lambda\in K$. In the other case one can compute $N\ge1$ and $\Delta\in K$, $\Delta>0$, giving $V\le\lambda-\Delta/N$. The comparison also applies to a given primitive Alice game with complete three-state Bob when its full tight relation on the compact centered domain has the form of Theorem 1.1.

**Proof.** Against each Alice edge $e$, let $M_e(i,j)$ be the payoff for Bob's edge $i\to j$, for $i,j\in\{0,1,2\}$. For an Alice word $w=e_1\cdots e_n$, define $F_w=F_{e_n}\circ\cdots\circ F_{e_1}$. Splitting the Bob response at its last edge gives the literal recursion

$$
F_e(S)_j=\min_i\{S_i+M_e(i,j)\},\qquad
S_{\mathrm{in}}=(0,0,0),\qquad W(w)=\min_j F_w(0)_j.            \tag{10}
$$

The zero vector gives free choice of Bob's initial vertex and the last minimum gives free choice of his terminal vertex. Write $H_n$ for the maximum of $W(w)$ over legal length-$n$ Alice words. Write $b(S)=\frac13\sum_j S_j$, and use $(x,y)=(S_1-S_0,S_2-S_0)$ as literal projective coordinates.

Each $F_e$ is order preserving and commutes with addition of a common scalar to all scores. Therefore $\|F_w(S)-F_w(S')\|_\infty\le\|S-S'\|_\infty$ for every word. Also

$$
B=\max_{e,i,j,k}|M_e(i,j)-M_e(i,k)|
$$

bounds the spread of every one-step output. For two columns, use the minimizing row of one column as a candidate for the other and exchange the columns. Centered outputs belong to the compact polyhedron $D_B=\{S:b(S)=0,\ \max_j S_j-\min_j S_j\le B\}$, which also contains the zero start. The terminal minimum is within $B$ of the mean at every positive length. In particular every output of a length-$n$ word from zero is componentwise at most $(H_n+B)\mathbf 1$. Applying monotonicity and scalar equivariance to the next $m$ steps gives $H_{n+m}\le H_n+H_m+B$ for $n,m\ge1$. Subadditivity of $H_n+B$ gives the ordinary limit $V=\lim H_n/n$, finite by the bounds on the payoff entries. In a primitive Alice graph a prescribed initial vertex can reach any vertex by a path of one common finite length. Prepending such a path and using nonexpansiveness changes the payoff by at most a constant independent of the remaining length. This gives the same normalized value with a prescribed Alice vertex.

For the game comparison put

$$
m(e)=\tfrac13\min_{\pi}\sum_j M_e(\pi(j),j),\qquad
\lambda=\max_{\gamma}\frac{\sum_{e\in\gamma} m(e)}{|\gamma|},
                                                                    \tag{11}
$$

where $\pi$ ranges over permutations and the maximum runs over directed cycles. It suffices to enumerate simple directed cycles. Summing the candidate inequalities for a minimizing assignment gives $b(F_e(S))-b(S)\le m(e)$. There is a vertex potential $P$ with $m(e)\le\lambda+P(\mathrm{src}\,e)-P(\mathrm{dst}\,e)$. Indeed take $P(v)$ to be the maximum weight of a walk starting at $v$ in edge weights $m(e)-\lambda$, including the empty walk. Nonpositive cycles can be dropped, so a finite search suffices, and prepending one edge proves the inequality. The continuous, scalar-invariant loss

$$
L_e(S)=\lambda+P(\mathrm{src}\,e)-P(\mathrm{dst}\,e)
                   -b(F_e(S))+b(S)                              \tag{12}
$$

is nonnegative. A tight edge means $L_e(S)=0$. This requires equality in the potential inequality and that a minimizing assignment attain the column minima. These are weak affine score-difference tests over $K$. Thus the tight relation can be computed on $D_B$. When supplied in the stated model it can be decided by Theorem 1.1. In a given game a proposed identification of the tight guards and updates can be checked by finite affine feasibility, splitting failures of weak rows into strict inequalities.

The losses telescope, giving $V\le\lambda$. If a virtual infinite tight path starts from a centered score, its mean after $n$ steps is $n\lambda$ plus the bounded potential difference. Its terminal minimum is at least that mean minus $B$. Playing its legal Alice word from actual zero changes the terminal minimum by at most the norm of the virtual initial score, by nonexpansiveness. A prescribed Alice start is handled by the same bounded-length bridge. Thus an infinite tight path implies $V=\lambda$ for the physical game. Exact tight survival from literal zero is a separate predicate from equality of the normalized value, which uses a bounded change of initial scores.

Suppose no infinite tight path exists. By compactness there is a length $N$ with no tight word from any centered score in $D_B$. The sum of losses along a fixed $N$-word is a nonnegative continuous function of its starting score, and a zero would realize a tight word. Its minimum on $D_B$ is positive. Take the minimum $\Delta$ over all legal $N$-words. It is computable over $K$ by enumerating column minimizers at every step. Each such choice gives weak affine inequalities and affine scores on a compact chamber of the initial score space. Minimize the resulting affine loss on every nonempty chamber. Every physical block of length $N$ then loses at least $\Delta$ because its centered starting score is in $D_B$. The potential contributes only a bounded endpoint term, and $W$ is at most the terminal mean. Division by the total length gives $V\le\lambda-\Delta/N$.

For the realization, discard empty guards and combine repeated bounds with the same ordered pair by taking the minimum. Add redundant bounds for missing pairs on the bounded guards. Write a guard as $z_j-z_i\le c_{ij}$ for all $i\ne j$. For its literal displacement $(\eta_1,\eta_2)$ put

$$
d_0=-(\eta_1+\eta_2)/3,\qquad d_j=d_0+\eta_j\quad(j=1,2),
\qquad
M_e(j,j)=d_j,\qquad M_e(i,j)=d_j+c_{ij}\quad(i\ne j).           \tag{13}
$$

The diagonal candidates make the mean nonincreasing. Equality holds exactly when all of them minimize their columns, equivalently when the guard holds with its ties. The projective update there is the required literal translation. At any point of the nonempty guard, summing the candidate inequalities for a permutation gives assignment sum at least zero after canceling the input scores. The sum on the diagonal is zero, so $m(e)=0$.

Add a connector with constant matrix $-1$ from every Alice vertex to every Alice vertex, including all loops. It sends the scores to $(\min_i S_i-1)\mathbf 1$, losing at least one in mean. To set the cap to zero even if the original controller has no cycle, include two auxiliary phases with zero-displacement edges in opposite directions, one guarded at $(0,0)$ and the other at $(1,1)$. They give a zero assignment cycle and have no two-step tight word. Give the auxiliary phases the same connectors. Both adjacency matrices are positive. The cap is zero and every infinite tight path comes from the original controller. Any closed infeasible horizon at least two for the controller also gives a horizon without tight words on $D_B$, since all other edges are either strict-loss connectors or the isolated tight auxiliary moves. Conversely, an infinite controller path supplies a virtual tight path, whose centered scores after its first step are in $D_B$. The game conclusions now follow from (10)–(12). Adding a common scalar in $K$ to every payoff translates both $V$ and $\lambda$ by that scalar.

## 7. Cuts, fibres and seams

**Proposition 7.1 (An oblique guard and a literal cut).** Set $\theta=\sqrt2-1$, $\alpha=\theta$, $\beta=\theta/2$, and $f(x)=\lfloor x+\theta\rfloor$ on the half-open chart. Take $g(x)=x$ on that chart. The mean is $\theta$, and (2) follows from $x-\{x+\theta\}=-\theta+\lfloor x+\theta\rfloor$. Use one phase and, on each full branch, allow each nonempty intersection of its domain with a line

$$
y+(1+\beta)x=m/2,\qquad m\in\mathbb Z.                          \tag{14}
$$

The system survives from literal $(0,0)$ on a two-circle fibre. If only integral levels in (14) are retained, the maximal feasible horizon is one.

**Proof.** Since $\beta\theta=1/2-\theta$, the coordinates $A=[x+z]$, $t=[-x]$ give increments $1/2,-\theta$. The two circles for $c=0$ are exchanged each step. With half-open representatives and the floor convention the wrap $a$ equals the step value. If $F_n=\lfloor n\theta\rfloor$, the path from zero has $x_n=\{n\theta\}$, $y_n=\{\beta F_n\}$ and

$$
y_n+(1+\beta)x_n=n/2-F_n-\lfloor\beta F_n\rfloor .
$$

Thus its guards hold at every input. The lines are planar-null and contain open arcs of their fibre, where their equalities retain sign zero. For the integral-level variant the change of $y+(1+\beta)x$ modulo one on any full branch is $1/2+\beta(f-a)$. Since $f,a\in\{0,1\}$ and $0<\beta<1/2$, it is never integral, including at cuts and seams. Hence a second edge is impossible, and the half-open move from zero gives a first one.

At the literal cut input $(1-\theta,0)$ in the full relation, the choices include $(f,a,b)=(0,0,0)$ with output $(1,0)$ and $(1,1,0)$ with output $(0,\beta)$. For a separate controller in this same step model, retain only the first of these moves at its singleton input in one phase. It has a one-step path and no two-step path. If the edge instead leads to a second phase allowing all full branches, the same prescribed cut start survives through the literal $x=1$ seam. These controllers use the original cut domains of (1).

**Proposition 7.2 (Seam alternation and a physical gap).** Set $\alpha=\beta=\theta$ and $f=0$. In one phase, for each legal closed $x$ wrap $a$, retain the two maps

$$
(x,0)\mapsto(x+\theta-a,1),\qquad
(x,1)\mapsto(x+\theta-a,0).
$$

The guards use $x\in[0,1-\theta]$ for $a=0$ and $x\in[1-\theta,1]$ for $a=1$, and the displayed input $y$. Use the redundant bounds $|x-y|\le1$ in (13). The resulting difference-guard game with its negative connector has cap and value zero. Deleting all edges from $y=1$ to $y=0$ retains cap zero and gives $V\le -1/6$.

**Proof.** The only fibre with enabled edges has $[y]=0$. Each generic letter exchanges the two literal lifts. The tags for the two $x$ wraps can differ, but both induce the same permutation of the lift states and of their four subsets. For a witness one may take the letter for no $x$ wrap. The wait to it is at most one step on a generic orbit, since after a wrap the new $x$ is less than $\theta<1-\theta$. Its image satisfies (6). From physical zero, choose half-open $x$ and alternate the two $y$ values. All moves are tight. For the resulting length-$n$ Alice word $w_n$, (10) gives the terminal minimum

$$
W(w_n)=-\frac{\{n\theta\}+(n\bmod 2)}{3}.
$$

Every guarded edge is a loop with assignment mean zero, so auxiliary phases are unnecessary. If the down edges are removed, the horizon two is infeasible for tight words because an up edge ends at literal $y=1$. Collapsing the two seam lifts would give a spurious two-step path.

For the gap use (13) with the two $y=0$ rows and redundant $|x-y|\le1$. For an up edge let $\ell_j=S_j+d_j-F_e(S)_j\ge0$ be the column deficits. The two $y$ rows give $\ell_0\ge-y$ and $\ell_2\ge y$ even off the guard. The next projective coordinate satisfies $y'=y+1+\ell_0-\ell_2\ge 1-\ell_2$. On a second up edge $\ell_2'\ge y'$, so $\ell_2+\ell_2'\ge1$. In such a block the total mean loss is at least $1/3$. A block containing the connector loses at least one. Divide the two-step loss bound by two and use the bound of the terminal minimum by the mean.

**Proposition 7.3 (Prescribed starts on a surviving set).** Both decision branches can distinguish prescribed phases or literal lifts even when free survival holds.

**Proof.** For the zero step use two phases $P,D_0$ and loops for both legal $x$ wraps preserving literal $y$. At $P$ use separate guards for $y=0$ at every $x$ and for $y=1$ at $x\le1/2$. At $D_0$ allow only $y=0$ and $x\le1/2$. The starts $(P,1/4,0)$, $(P,1/4,1)$ and $(D_0,1/4,0)$ all take one step. Only the first survives, since the second and third are blocked at $x=1/4+\theta>1/2$. The orbit at $[y]=0$ is the same in all three tests. The generic letter for $1-\theta<x<1$ has image $\{\varnothing,\{(P,0)\}\}$ on the full powerset. This letter occurs at time one on the specified orbit and its image is preserved by all generic letters on the fibre.

For the Haar case take $\alpha=\beta=\theta$, with $f=1$ on the first open half and $f=0$ on the second. Use phases $A,E,D_0$. On every full branch use edges $A\to A$, $A\to D_0$ and $E\to D_0$ with the full branch domain as guard, and give $D_0$ no exit. Add $E\to A$ only at $(1,0)$ on the $f=0$ branch of displacement $(\theta-1,0)$. From $E$ at $(1,0)$ there is a surviving path to $A$. From $E$ at $(0,0)$ every first edge ends in $D_0$. Although both starts project to the same torus point, their literal phase-control decisions differ. On generic points a two-letter factor has subset image $\{\varnothing,\{A,D_0\}\}$, preserved by the generic return actions. A two-edge reading from $A$ can choose to end in $D_0$. This is the reason the proof of Theorem 4.1 joins at the entrance phase.

## 8. Sources, provenance and scope

**Literature status.** The offline payoff, the limit in equation (6), and Question 6.1 are literature-attested in Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, dated 22 March 2026. The minimum in that equation runs over full Bob walks in $G$, as the displayed formula and payoff domain specify. Theorem C gives rationality and finite-time computation for integer payoffs on primitive graphs. Section 6 gives the rational-payoff extension by clearing denominators. The two parts of Question 6.1 ask for exact computation and membership in $K$ for arbitrary primitive graph pairs with $K$-valued payoffs. Theorem D's joining formula is stated with integer payoffs. The public arXiv record lists one version and no journal reference. [arXiv record](https://arxiv.org/abs/2603.21449) · [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Theorem C](https://arxiv.org/html/2603.21449v1#Thmthm3) · [Theorem D](https://arxiv.org/html/2603.21449v1#Thmthm4) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The measurable character-cohomology method is literature-attested in Mélanie Guenais and François Parreau, *Eigenvalues of transformations arising from irrational rotations and step functions*, arXiv:math/0605250v1, §§1.1 and 4. Their Theorem 1 gives the Ostrowski criterion for the centered interval step. Their Theorem 2 gives sufficient partition and summability conditions for a general centered step, with a necessity statement under the hypothesis that no nonempty proper subset of jumps has integral sum. The normalized vertical character equation in §2 corresponds in their equation (2) to the centered step $\phi=k\beta(f-\mu)$, the constant $t_0=-k\beta\mu$ and the transfer $1/h_k$. In their convention the jump parameter at $c$ is $-k\beta J(c)$. For a quadratic rotation the partial quotients are bounded, so $\sum_n |b_n|/a_{n+1}<\infty$ forces the integer Ostrowski coefficients to have finite support. Within a partition block satisfying their condition (i), an integral sum of the scaled jumps forces the original integer jump sum to vanish. Proper subsets of the jumps can cancel in this model. Theorem 2.1 covers those cases by the direct quadratic norm and phase calculation (4). The exact class test, constructive real transfer and finite closed-controller decisions as stated here are repo-derived. [Guenais–Parreau, §1.1](https://arxiv.org/html/math/0605250#S1.SS1) · [Theorem 1](https://arxiv.org/html/math/0605250#Thmtheo1) · [Theorem 2](https://arxiv.org/html/math/0605250#Thmtheo2) · [Necessity hypotheses in §4.1](https://arxiv.org/html/math/0605250#S4.SS1)

**Proof sources and authorship.** The pinned Theory PR #134 supplies the closed relation, the uniform hitting and minimum-image method in the rational nonintegral case, and the physical assignment comparison. This companion uses the Codex proof in *q61-quadratic-step-cocycle-dichotomy.txt* and the independent ChatGPT Pro derivation in *q61-closed-skew-combined-oracle-review.txt*. Pro recorded the correction $v-\beta n$ in (4). The separate Codex cut-class audit checked the class-count and Fourier arguments on an earlier version and identified the need to state the marginal and chart conclusions precisely. The proof here uses Haar one-time marginals of invariant path-law limits and gives the cyclic charts and literal lift tests explicitly. For the affine case and examples the proof sources are *q61-affine-conjugate-closed-guards.txt*, *theory-q61-resonant-fibres-20261201/proof.txt* and *q61-resonant-fibre-quantitative-certificate.txt*. The two prescribed-start constructions use *q61-prescribed-algebraic-closed-start.txt* and *q61-prescribed-start-haar-branch.txt*, respectively. [Theory PR #134](https://github.com/the-omega-institute/trureturing-source-theories/pull/134) · [Pinned Theorem 4.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/7e0f4505384b57908dadfa612fead98fcbf9d091/docs/develop/theory/MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md#4-primitive-realization-and-the-free-endpoint-value)

Codex prepared this synthesis with the canonical Theory writing skill. The earlier proof for PR #134 had one independent sshx approval. For the extension, the independent Codex cut-class audit returned a comment, the Codex affine-guard and quantitative audit accepted the free-start argument with its quantifier stated explicitly, and two further Codex audits approved the respective prescribed-start tests, with the Haar join at the entrance to the witnessing box. The proof and these execution-based audits used separate Codex sessions in the same model family. The ChatGPT Pro derivation accepted the free-start dynamical argument with the corrected phase identity and the subset-image convention in §3. The transfer used here is proved in §6 and comes from the independently audited primitive realization of PR #134. These are ordinary proofs, with finite exact replays for specimens. Formalization remains outstanding.

The finite replay in the research archive, `q61-full-closed-skew-delivery-20261201/replay.py`, uses rational coefficient pairs in $K$. It checks the corrected phase identity on convergents for an irrational-mean step, the two literal cut moves, 128 steps each for the oblique-guard orbit and the physical seam alternation, the seam subset actions, and the prescribed-start distinctions. For 120 words of lengths one through four in the up-only game it also compares the literal recursion with direct enumeration of Bob walks with both endpoints free. The general assertions use the proofs above.

**Scope.** Theorems 1.1 and 6.1 concern the stated two-coordinate integer-step relation and its difference-guard primitive realization. Equality returns the exact value at the mean-assignment bound. A negative threshold decision certifies a strict upper bound in $K$ for $V$. Exact recovery of $V$ in the strict-gap case remains open here. The original exact-value and field-membership questions for arbitrary primitive graph pairs, and the unrestricted closed translation decision problem, remain open.

## 追加锚（本行以下为增补区）

## 9. Finite-dimensional vector skew extension

The vector companion applies the scalar phase obstruction of Theorem 2.1 to each nonzero transverse character via the finite flat cover. It gives the free-start decision for arbitrary finite vector dimension using relative parameter cells, literal lift bits and finite physical closed-word certificates. [Vector step companion](MEYEROVITCH_YOUNG_QUADRATIC_VECTOR_STEP_SKEW.md)

## 追加锚（本行以下为增补区）
