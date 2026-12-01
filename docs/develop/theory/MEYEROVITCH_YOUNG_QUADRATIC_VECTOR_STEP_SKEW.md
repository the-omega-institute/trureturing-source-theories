# Meyerovitch–Young Q6.1 — Closed survival for quadratic vector step skews

A companion to the closed assignment-threshold and scalar quadratic step volumes. It decides infinite survival with free physical starts in every finite dimension and transfers the decision to the assignment threshold for a class of primitive offline games. [Closed phase control, #134](MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md) · [Scalar quadratic step skews, #138](MEYEROVITCH_YOUNG_QUADRATIC_INTEGER_STEP_SKEW.md)

## 1. The physical input and the decision theorem

Let $K=\mathbb Q(\sqrt2)$ and $\mathbb T=\mathbb R/\mathbb Z$. The input has irrational $\alpha,\beta\in K$ and an integer-vector step function $f\colon\mathbb T\to\mathbb Z^r$ with finitely many cuts in $K/\mathbb Z$. Insert $0$ as a cut if needed and write $I_i$ for the consecutive open intervals in $[0,1]$, with values $f_i$. A physical branch has displacement $\delta=(\alpha,\beta f_i)-n$ for $n\in\mathbb Z^{r+1}$. Its domain consists of $p=(x,y)\in[0,1]^{r+1}$ with $x\in\overline I_i$ and $p+\delta\in[0,1]^{r+1}$, with the interval closure taken in the physical lift. It sends $p$ to $p+\delta$. The cube bounds leave finitely many wraps. An interior cut allows the two adjacent vector values, each as a whole. The intervals adjacent to the circular seam use their respective endpoint lifts.

A finite directed phase graph specifies the allowed transitions. Each edge has a branch tag and a closed $K$-polyhedral guard contained in that branch domain. A finite union of such guards can be split into parallel tagged edges. A permitted path uses the actual endpoints in the cube at every step. Both its initial controller phase and its real physical point are free.

The free-start decision is Theorem 5.1. A surviving parameter is the parameter of a permitted tail in the flat coordinates of §2. The $K$ hypotheses concern cuts and guard coefficients as well as the rotation and vertical increment. For example, with $f=0$, all horizontal wraps and a guard $y_1=\gamma$ for $\gamma\in(0,1)\setminus K$, survival is possible and every physical start has $y_1=\gamma$.

## 2. The cut-class lattice and the finite circle cover

**Proposition 2.1 (Integral splitting and the flat cycle).** Write $J(c)=f(c+)-f(c-)$, including the circular jump. Group the cuts by $c-c'\in\mathbb Z+\mathbb Z\alpha$ and write $S_C=\sum_{c\in C}J(c)$. The lattice
$$
L_0=\{a\in\mathbb Z^r:a\cdot S_C=0\text{ for every class }C\}
$$
has an effectively computable basis that extends to the rows of a unimodular matrix $V$. The first $m=\operatorname{rank}L_0$ coordinates $f_F$ of $Vf$ admit a piecewise $K$-affine transfer to their mean $\mu_F$. For the remaining $s=r-m$ coordinates $f_S$, every nonzero integral character $k$ gives a scalar step $k\cdot f_S$ with a nonzero class sum. The flat dynamics has a finite cycle of circles over each parameter. Its projection to the horizontal rotation is a finite cover, with a bijection between successive fibres.

**Proof.** The class tests and the integer offsets inside a class are exact in the rational basis $(1,\alpha)$ of $K$. The kernel of the integer matrix of class sums is saturated, by torsion freeness of the target. Integer normal form gives a basis and a unimodular completion. A nonzero row $(0,k)V$ lies outside $L_0$, giving the assertion about the complementary characters.

For each flat coordinate write the cuts of a class as $c_*+j\alpha$ modulo one and extend the jump sequence $J_j$ by zero. Set $d_j=\sum_{\ell\ge j}J_\ell$. Zero total makes this sequence finitely supported and $d_j-d_{j+1}=J_j$. Prescribe jumps $d_j$ for a periodic function $g$ and choose its slope to be minus the sum of the prescribed jumps over all classes. The continuous increment cancels the jumps around the circle. An initial one-sided value in $K$ makes its pieces $K$-affine. The jumps of $g-g\circ R$ are $J_j$ for $R(x)=[x+\alpha]$, and its slope is zero away from the cuts. Integrating identifies the remaining constant, giving $f_F=\mu_F+g-g\circ R$. Use an empty transfer when $m=0$.

Choose a finite set $E\subset K/\mathbb Z$ that contains the seam, the $f$ and $g$ cuts, and the preimages needed to use the identity and the next $g$ chart. The horizontal residue always advances by $\alpha$, so it visits $E$ only finitely often on any physical path. On the remaining tail, write $(Y_F,Y_S)=Vy$ on the torus and put $z=Y_F+\beta g(x)$ and $w=Y_S$. Then $(x,z)$ translates by $\delta_F=(\alpha,\beta\mu_F)$ and $w$ translates by $\beta f_S(x)$.

Write $\delta_F=a+b\alpha$ with $a,b\in\mathbb Q^{m+1}$ and $b_0=1$. Choose the primitive integer vector $v$ positively proportional to $b$, so $b=v/v_0$ and $v_0>0$. Complete it to a unimodular basis and choose $U\in\operatorname{GL}_{m+1}(\mathbb Z)$ with $Uv$ the last unit vector. In the coordinates $(A,t)=U(x,z)$ on the torus the increment is $(\rho,\eta)=U\delta_F$. The vector $\rho$ is rational and the coefficient of $\alpha$ in $\eta$ is $1/v_0$. If $d$ is the order of $\rho$ on $\mathbb T^m$, the circles $A=c+j\rho$ for $j\in\mathbb Z/d\mathbb Z$ are distinct and cycle under the update. The return on each circle translates by the irrational $d\eta$. This cycle is the orbit closure of each of its flat points. Replacing $c$ by $c+j\rho$ only relabels the cycle. Use $d=1$ when $\rho=0$ and $U=(1)$, $v_0=1$, $t=x$ when $m=0$.

On $B=(\mathbb Z/d\mathbb Z)\times\mathbb T$ write $S(j,t)=(j+1,t+\eta)$ and let $p_c(j,t)$ be the first coordinate of $U^{-1}(c+j\rho,t)$ modulo one. The $t$ coefficient is $v_0$. Thus $p_c$ has $D=dv_0$ sheets, and $p_c\circ S=R\circ p_c$. Invertibility of $S$ and the constant preimage count give a bijection $p_c^{-1}(x)\to p_c^{-1}(Rx)$. In lifted charts all these formulas are jointly $K$-affine in the parameters and the spatial coordinates after finite wrap choices.

## 3. Haar measure and uniform closed hitting

**Theorem 3.1 (Haar on the singular torus).** For every real $c$, use the full auxiliary closed relation on $X=B\times\mathbb T^s$. The base advances by $S$ and $w$ advances by $\beta(Vf_i)_S$ whenever $p_c(j,t)$ lies in the circular closure of $I_i$. The one-time marginal of every stationary auxiliary path law is $\lambda_B\times\operatorname{Haar}(\mathbb T^s)$, where $\lambda_B$ is uniform on the phases and Haar on each circle. For every nonempty open spatial box $O$ inside one cyclic phase, every auxiliary path at $c$ hits $O$ by some common finite time $H$, including paths using either branch at cuts. The same $H$ works for $c'$ near $c$. For $K$-valued parameters and boxes with $K$ endpoints the bound has a finite exact test.

**Proof.** Each cyclic phase has the same mass in an $S$-invariant probability. The conditional law in a phase is invariant under the irrational rotation by $d\eta$, hence is Haar by the circle Fourier coefficients. Those rotations also give ergodicity of $S$ under $\lambda_B$. The pushforward by $p_c$ is Haar on the horizontal circle. In particular, the $x$ cuts and $E$ have zero mass.

For $k\in\mathbb Z^s$ let $h_k(b)$ be the conditional expectation of $e^{2\pi i k\cdot w}$ over $b\in B$. Stationarity and the deterministic update away from the cuts give
$$
h_k(Sb)=e^{2\pi i\beta (k\cdot f_S)(p_c(b))}h_k(b)
$$
almost everywhere. For example, the equation follows by testing stationarity against bounded functions of the new base point and using invertibility of $S$. The modulus is invariant. If $k\ne0$ and this coefficient is nonzero, divide by its constant positive modulus to obtain a measurable unit solution $h$. The product $H_0(x)=\prod_{p_c(b)=x}h(b)$ is measurable by finite circle inverse branches. Their counting average integrates to $\lambda_B$, since each inverse branch on a phase has slope $1/v_0$. Thus a null exception to the equation on $B$ affects only a null set of horizontal residues. The bijection of successive fibres gives
$$
H_0(Rx)=e^{2\pi i D\beta (k\cdot f_S)(x)}H_0(x)
$$
almost everywhere, with unit modulus.

For clarity, the scalar obstruction from Theorem 2.1 of the scalar companion applies to this equation at frequency $D$. Let $F=k\cdot f_S$ and $F_q=\sum_{i=0}^{q-1}F\circ R^i$. Distinct translated cut residues at length $q$ have separation at least $\kappa/q$ for some $\kappa>0$. A short difference lift has a bounded common denominator in $\mathbb Z[\sqrt2]$, nonzero field norm bounded below in magnitude and conjugate of size $O(q)$. A nonzero class sum appears at $q-O(1)$ distinct jumps of $F_q$ where all cuts of that class contribute. At least one neighbouring interval at each of those points has $F_q\ne L$ for any prescribed $L$. Each interval counts at most twice, giving a positive uniform lower bound for the measure of $\{F_q\ne L\}$ for large $q$.

At convergents $p/q$ to $\alpha$, the first $q$ orbit points are within $1/q$ of a translated $q$-grid, so counting points in the step intervals gives $F_q-q\mu=O(1)$ off the translated cuts, where $\mu=\int F$. Write $\mu=M+N\alpha$ and $\beta\mu=A+B_1\alpha$ with rational coefficients and put $D_q=F_q-Mq-Np$. These residuals range over a fixed finite subset of $\mathbb Q$. The exact phase identity is
$$
\beta F_q=Aq+B_1p+\beta D_q+(B_1-\beta N)(q\alpha-p).
$$
On $D_q\ne0$, the rational part $D(Aq+B_1p)$ has fixed denominator and the irrational part $D\beta D_q$ ranges over a finite set. Their sum is uniformly separated from the integers. The last term, even after multiplication by $D$, tends to zero. Since $D_q\ne0$ on a set of uniformly positive measure, the phases at frequency $D$ fail to converge to one in probability. A unit solution would make the iterated phases $H_0(x+q\alpha)\overline{H_0(x)}$, which tend to one by translation continuity in $L^2$. This contradiction eliminates every nonzero $k$. The scalar phase identity is equation (4) of the published scalar companion, with the variables renamed here. [Pinned scalar phase source](https://github.com/the-omega-institute/trureturing-source-theories/blob/1a96dfef35eb71f81b49bf66fa1dc89b07daaf0b/docs/develop/theory/MEYEROVITCH_YOUNG_QUADRATIC_INTEGER_STEP_SKEW.md#2-the-cut-class-criterion)

The zero coefficient is one and the characters determine Haar almost surely on the transverse torus. For $s=0$ the base law already gives the claim. A stationary law exists by the half-open selector, which preserves the product measure by the base transformation and the fibre translations.

The auxiliary relation is jointly closed in the torus parameter and the two auxiliary points. Its one-sided path space at $c$ is compact and its shift is continuous. Every limit of empirical measures of shifts is stationary by telescoping. Evaluation at time zero is continuous, and its limit law has full support by the preceding proof. Consequently no full auxiliary path or suffix can avoid a nonempty open box. Arbitrarily long avoiding prefixes would give an infinite avoiding limit by compactness. Every finite auxiliary prefix extends, because there is an outgoing closed branch at every point. The set of avoiding prefixes at times $0,\ldots,H$ is closed and compact jointly with $c'$. Its parameter projection is closed and omits $c$ when the bound holds there, proving the local claim.

For the finite test use closed cube representatives of the torus coordinates and enumerate phases, interval choices and all admissible wraps in the transition congruences. A circular seam admits both representatives. The complement of a box strictly inside a chart is a finite union of weak affine tests within its phase and the full space in every other phase. Exact affine feasibility over $K$ tests avoidance at all $H+1$ points. Searching for an infeasible avoidance system terminates by the hitting argument.

## 4. Literal lifts and finite languages on parameter cells

**Proposition 4.1 (Generic factors and parameter cells).** At a real parameter $c$, a permitted physical path with a tail at $c$ exists exactly when every generic factor on its auxiliary space permits a compatible finite path. Every generic factor occurs with bounded gaps along every generic orbit. For each $L$ there is an effective finite partition in parameter charts into relatively open $K$-polyhedral cells where the entire generic factor list through length $L$ is constant. Each cell has dense $K$-points. For $c\in K^m$ every open spatial box contains a generic starting point with rational spatial coordinates.

**Proof.** Use half-open representatives for $c$ and $u=(t,w)$, with $j$ discrete. Off $E$ reconstruct the physical torus point by
$$
(x,z)=U^{-1}(c+j\rho,t)\pmod1,\qquad
y=V^{-1}(z-\beta g(x),w)\pmod1 .
$$
For each one-step chart, choose wraps and step pieces for both the current and next representatives. The change of coordinates agrees with the original torus update at good $x$. Each reconstruction uses finitely many choices and is $K$-affine jointly in $(c,u)$ on the chosen chart.

Give every physical coordinate a lift bit. Bit zero uses the half-open value and bit one uses that value plus one when the value is zero. The enlarged controller states consist of the original phase and the vector of $r+1$ lift bits. A letter is the set of tagged physical edges whose current and next lift choices are valid, whose guard holds, and whose prescribed translation gives the exact next closed point. Include the branch domain tests. The shared state bit makes the output lift of one edge the input lift of the next. The same torus coordinate can therefore have different behaviours at the two literal endpoints.

Collect the affine forms used for every one-step chart at each phase, including the spatial chart boundaries, the pullbacks of $E$, and all the guard, update and lift tests. At fixed $c$ remove the zero hyperplanes of forms with nonzero $u$ coefficient. These are Haar-null in each phase. The pullbacks of $E$ are null by the nonzero horizontal degree. Keep all three signs of tests constant in $u$. In particular a spatial chart can lie in an entire guard face or physical seam and retain its zero signs and valid lift choices. The letter is locally constant in $u$ off the removed sets.

An auxiliary orbit is generic when it avoids these walls at every nonnegative time under the half-open selector. The selector preserves product Haar by translation on each fibre over $S$, so the union of the preimages of the walls is null. Every generic finite word has a witnessing open spatial region at its starting phase. All its nonconstant signs are strict, the chosen updates on the itinerary are translations, and the constant signs hold in the chart. A box $O$ with $K$ endpoints and closure inside that region witnesses the word. Conversely, every nonempty open region with witnessing signs contains a generic start. Theorem 3.1 applied to $O$ gives bounded recurrence of the word along every generic orbit.

A permitted physical path may lie on test walls. Pair its good-$x$ tail with its auxiliary path at $c$ and take a stationary empirical limit in the product of the two compact path spaces. The physical space records the literal points, phases and edge tags, and is compact by closedness of its guards and exact updates. The horizontal residue identity is closed, and the remaining projection identities extend to every point in the closure off $E$ by continuity there. The stationary auxiliary marginal is product Haar at each time by Theorem 3.1. Almost surely the paired path avoids $E$ and the removed walls at all times. Such a sample is a permitted physical path coded by a generic auxiliary orbit. It sees all generic factors. Conversely, choose one generic orbit if every generic factor is accepted. Its finite prefixes all have compatible tagged state paths. The finitely branching tree of those paths has an infinite branch. Its shared bits and exact endpoint tests reconstruct a permitted physical path.

For a finite length $n$, enumerate the phases, wraps, step pieces and charts along an itinerary and pull back its tests to the initial $u$. With the choices fixed the spatial updates are translations by $K$-vectors, so all tests are $K$-affine in $(c,u)$. Use strict signs for the forms with nonzero spatial coefficient and all three signs for the others. Require the interior of the spatial representative cube and the domain of the chosen itinerary. Nonempty spatial sections of the sign systems are open. They yield precisely the generic words. To see completeness when extra inactive alternatives add rows, perturb inside a word's witnessing region to avoid finitely many extra proper hyperplanes.

Eliminate $u$ by Fourier–Motzkin elimination over $K$, keeping a comparison strict whenever either paired bound is strict. Equalities may be eliminated by substitution or expressed by opposing weak bounds. Refine by all resulting parameter signs for $n\le L$, including the boundary faces of the half-open parameter chart. This determines absence as well as presence of each word. Every nonempty sign cell is relatively open in the affine space of its zero rows. Elimination gives a $K$-point and a basis of directions over $K$ for that space. Taking rational coefficients along the basis shows relative density, including the zero-dimensional and empty-parameter cases.

A fixed witness box for a word persists near its parameter within the relative sign cell of its constant-in-$u$ tests. Each strict spatial sign has a positive margin on the box closure, and the constant signs, including zeros, are fixed on the cell. Intersecting with a small $K$-box in parameter coordinates lets the same witness coexist with the local hitting bound from Theorem 3.1.

For a $K$-parameter, choose a positive integer $D_0$ clearing the denominators of all specialized wall coefficients and offsets, $\eta$ and the singular increments in the basis $(1,\sqrt2)$. Every later canonical representative has the form $u+\ell$ with $\ell\in D_0^{-1}\mathbb Z[\sqrt2]^{s+1}$. Starting at $u=m_0/p$ with integer vector $m_0$ and prime $p$, a wall hit $a\cdot(u+\ell)+b=0$ implies
$$
(D_0^2 a)\cdot m_0=0\pmod{p\mathbb Z[\sqrt2]} .
$$
For each wall, one of the two integer coefficient vectors of $D_0^2 a$ is nonzero, and stays nonzero modulo all sufficiently large primes. Avoiding its congruence excludes at most $p^s$ grid points per wall in the representative cube. A fixed open spatial box contains at least a positive constant times $p^{s+1}$ grid points for large $p$. This gives a rational generic starting point. If the fibre survives, the compatible infinite lift on this orbit starts in $K^{r+1}$ by reconstruction, and every physical translation belongs to $K^{r+1}$.

## 5. Finite survival and mortality certificates

**Theorem 5.1 (Free-start closed-guard survival).** For the input of §1 and every finite $r$, existence of an infinite permitted path is decidable. A positive certificate specifies a $K$-valued flat parameter, a finite factor test and a verified hitting bound. A negative certificate is an infeasible finite horizon of the original physical closed words. Each surviving real parameter lies in a relatively open $K$-polyhedral cell of surviving parameters where one word, box, hitting bound and return test work throughout the cell. The $K$-points are dense in that cell. Every surviving $K$-parameter has a permitted path entirely in $K^{r+1}$.

**Proof.** Let $P$ be the set of enlarged controller states. A letter maps a subset of $P$ to the possible endpoints using that letter's tagged edges. Let $Q$ be the set of subset states reachable from $P$ over the complete alphabet of edge subsets, and write $Qv$ for the image of this set of states under a word $v$. The empty letter ensures that the empty subset is reachable. It is an absorbing state. By inclusion monotonicity, $v$ is rejected from $P$ exactly when $Qv=\{\varnothing\}$.

At fixed $c$ take a nonempty generic word $u$ of length $h$, a box $O$ witnessing it, and a verified bound $H$ for hitting $O$ from any auxiliary starting point. Set $C=Qu$ and require $|C|\ge2$. In the complete generic factor list through $2h+H$ test
$$
Cv=C\quad\text{for every generic factor }uv\text{ ending in }u
         \text{ with }2h\le |uv|\le 2h+H .
$$
To prove soundness, start at an occurrence of $u$ on a generic orbit. At the end of each chosen occurrence, look for a new start within the next $H$ time steps, including time zero of that suffix. Each string from a chosen start to the next chosen end is a tested factor with disjoint occurrences. The image of $Q$ through every chosen end remains $C$. Each generic factor occurs arbitrarily late, so it is contained between the first chosen start and some chosen end. A rejected factor in that string would collapse the image to the absorbing singleton. Thus all factors are accepted, which gives survival by Proposition 4.1.

For completeness, at a surviving parameter choose a nonempty generic $u$ minimizing $|Qu|$ among nonempty generic words. This image contains the empty state and a nonempty state. Whenever a generic factor $uv$ ends in $u$, stability of $Q$ under the letter maps gives $Q(uv)\subseteq Qu$. Minimality yields equality. Choose the witness box and hitting bound from §§3–4. The box and the bound persist on a relative neighbourhood of $c$. Refine that neighbourhood by the factor partition through $2h+H$ and a small $K$-box about $c$ inside the neighbourhood, intersected with the current parameter chart. This yields the stated relative $K$-cell, with the same test and dense $K$-points. The $K$-valued path assertion follows from Proposition 4.1.

Dovetail the enumeration of $K$-parameters, candidate words, phase boxes with $K$ endpoints and hitting bounds. At each candidate the witness signs on the box closure, the avoiding-prefix test and the generic factor tests are exact finite affine calculations. If a survivor exists the relative-cell argument gives an enumerated certificate.

In parallel, for each length enumerate every composable word in the original finite physical phase graph, with all closed guard and seam choices. For each word pull the successive closed guards and cube constraints back to the initial point by the literal partial sums of its prescribed translations. Exact linear feasibility over $K$ decides whether this system has a real solution. A horizon with no feasible words certifies mortality. If feasible words exist at every length, the finitely branching tree has an infinite branch of feasible words. Along that branch the feasible sets of initial points are nested nonempty compact subsets of the cube. Their intersection gives a permitted physical path. Hence one of the two searches terminates and the negative search uses the original closed model even at exceptional points.

## 6. Fixed Alice phase and free Bob endpoints

**Theorem 6.1 (Physical min-plus transfer).** For an input of §1 with difference guards, one can construct primitive Alice and complete Bob graphs with $K$-valued payoffs whose mean-assignment upper bound is zero. From each fixed Alice starting phase, the ordinary normalized offline value with both Bob endpoints free is zero exactly when the original physical system survives. In the mortal case one can compute a strict upper bound $-\Delta/n_0<0$ in $K$. The free Alice start gives the same limit. More generally the comparison decides equality at the assignment bound for a complete-Bob primitive game supplied with an effective path-preserving representation of its entire tight relation on the compact centered score set by the closed skew model of §1.

**Proof.** Put $q=r+1$ and $N=q+1$. Give Bob one edge per ordered pair of $N$ vertices, with indices $0,\ldots,q$. The score $S_i$ is the least cost to finish the current prefix at $i$. Put $p_j=S_j-S_0$ for $j\ge1$ and $p_0=0$. A difference guard has the form $p_j-p_i\le c_{ij}$ with the physical cube bounds explicitly included. Keep the smallest bound for repeated pairs, add the redundant bound $1$ for missing pairs with $i\ne j$, and discard infeasible edges. For an original edge with physical displacement $\delta$ use
$$
d_0=-\frac{1}{N}\sum_{j=1}^q\delta_j,\qquad d_j=d_0+\delta_j,
\qquad M(j,j)=d_j,\qquad M(i,j)=d_j+c_{ij}\quad(i\ne j).
$$

The exact offline recurrence for an Alice word is
$$
F_M(S)_j=\min_i(S_i+M(i,j)),\qquad
W(e_1\cdots e_n)=\min_j\bigl(F_{M_{e_n}}\circ\cdots\circ F_{M_{e_1}}(0)\bigr)_j.
$$
Induction on the last Bob edge computes the minimum over all full Bob walks. The all-zero input permits any initial Bob vertex, and the final column minimum permits any terminal Bob vertex.

Let $\overline S$ be the arithmetic mean of the scores and let $v_j=S_j+d_j-F_M(S)_j\ge0$ be the column deficit from the diagonal. Since the $d_j$ sum to zero, the mean loss is $\sum_jv_j/N$. It is zero exactly when the diagonal is minimizing in every column, which is equivalent to the full difference guard. In that case the projective update is exactly $p\mapsto p+\delta$ in the literal cube. At any feasible guard point, summing the column inequalities for any permutation cancels the $S_i$ and shows the assignment sum is at least zero. The diagonal attains zero.

Add an Alice connector with matrix identically $-1$ for every ordered pair of phases, including loops. A connector outputs the constant vector $\min_i S_i-1$ and loses at least one in mean. Include two auxiliary phases with a zero-translation edge in each direction, one guarded by $p=(0,\ldots,0)$ and the other by $p=(1,\ldots,1)$. Each is individually feasible, but two consecutive auxiliary edges cannot both be tight. Their cycle has mean assignment weight zero, whereas all assignment edge weights are at most zero. The maximum cycle mean of the minimum assignment means is therefore zero. Both graphs have positive adjacency.

For any complete Bob matrices, set $B_*=\max_{e,i,j,k}|M_e(i,j)-M_e(i,k)|$. Comparing two output columns using a row minimizing one and then exchanging the roles gives output spread at most $B_*$. Thus centered scores stay in the compact mean-zero set with spread at most $B_*$, including at the actual zero input. The min-plus maps are monotone and equivariant for adding a constant, which gives sup-norm nonexpansiveness for every composition. A virtual mean-zero lift of an infinite tight path has terminal minimum at least $-B_*$ on every positive prefix. From a fixed Alice phase prepend its connector to this path's phase. The actual input to the prefix is then the constant vector $-1$. Nonexpansiveness bounds the difference in terminal minima by the fixed initial sup distance. This gives bounded loss at every large horizon even if the virtual start is never physically reached from zero. Nonincreasing mean bounds the value above by zero.

If the original relation is mortal, take an infeasible horizon $n_0\ge2$. No augmented word of length $n_0$ can be tight throughout. An original tight step imposes the literal cube bounds, a connector loses at least one, and the auxiliary zero-translation guards are incompatible in sequence. Total mean loss is continuous, and the minimum $\Delta$ over the compact centered score set and the finite words of length $n_0$ is positive. To compute it, enumerate weak polyhedral chambers selecting a minimizing row for each column at each step. On each chamber the loss is affine and exact linear optimization is over $K$. Centering does not change loss. Each full block of length $n_0$ loses at least $\Delta$ in mean, and the terminal minimum is at most the terminal mean. This gives the stated strict bound.

To see existence of the limit for free Alice starts, let $A_n$ be the maximum of the literal costs $W$ at length $n$. Every score after an $n$-prefix is at most $A_n+B_*$ componentwise. Monotonicity and scalar equivariance then give $A_{n+m}\le A_n+A_m+B_*$. Subadditivity of $A_n+B_*$ and the one-step payoff bounds give a finite limit of $A_n/n$. A connector from the prescribed initial Alice phase to the phase of a free maximizing word costs one and adds one step. Together with the free upper bound, this gives the same limit from the prescribed phase.

For the more general representation statement, write $a(e)$ for the minimum assignment mean and $\lambda$ for its maximum cycle mean on Alice's graph. Let $L(i)$ be the maximal weight of a walk starting at phase $i$ with weights $a(e)-\lambda$ and the empty walk allowed. This is computed using simple paths because cycles have nonpositive weight. Then $a(e)\le\lambda+L(i)-L(j)$ for $e:i\to j$. Summing the candidate column inequalities for a minimum assignment bounds the mean increment by $a(e)$. Subtract the mean increment from $\lambda+L(i)-L(j)$ to get a nonnegative step loss. The potential terms telescope and are bounded at both endpoints. A surviving tight path supplied by the representation gives bounded loss compared with actual zero by the same nonexpansive comparison. When there is no tight path, compactness and finite branching give a finite horizon without any tight word on the centered score set. The same chamber computation gives a strictly positive block loss. The spread and subadditivity bound still gives the free limit. By primitivity, choose a common length of prefix from the fixed Alice start to every possible starting phase and one prefix per target. The finitely many actual prefix score vectors differ from zero by a bounded sup norm, so comparison at every large horizon gives the same limit. This sufficient condition assumes the supplied representation of the entire tight relation, preserving paths and their incidences.

## 7. The audited parameter wall and literal seam

**Proposition 7.1 (Survival on a parameter wall and four-step mortality at the lower seam).** There is a three-coordinate step input with two flat coordinates and one singular coordinate, a four-sheet cover, and difference guards surviving on the wall $c_2=0$. Its positive finite certificate works throughout $0\le c_1<1/100$ on that wall, with a one-letter witness and hitting bound $209$. A change of the target lift at the upper seam gives an infeasible physical horizon of four and a fixed-Alice offline value at most $-(\sqrt2-1)/80$ in the corresponding five-state Bob game. The positive and mortal games both have assignment bound zero.

**Proof.** Set $a=\sqrt2-1$, $b=a/4$, $\alpha=a$, $\beta=b$, and let $F=\mathbf 1_{[0,a)}$ and $h=\mathbf 1_{[0,1/2)}$. Use
$$
f(x)=(F(x),F(x)+h(x),h(x)-h(Rx)),\qquad R(x)=[x+a].
$$
Take the consecutive cuts $0,1/2-a,a,1/2,1-a,1$, with the endpoints of each interval retained in the physical model. The class sums at $0+\mathbb Z a$ and $1/2+\mathbb Z a$ modulo one are $(0,1,0)$ and $(0,-1,0)$. The flat coordinates can be taken along rows $e_1,e_3$ and the singular one along $e_2$. The transfers are $g_1(x)=\{x-a\}$ and $g_3=h$, and the flat means are $(a,0)$. Put $z_1=[y_1+b g_1(x)]$, $z_3=[y_3+b h(x)]$, and $w=[y_2]$. Take
$$
(A_1,A_2,t)=(x+2z_1,z_3,-z_1)\pmod1,\qquad
\rho=(1/2,0),\qquad \eta=-1/4+a/2 .
$$
Then $x=[c_1+j/2+2t]$, with degree two on each of the two phases. Advancing $(j,t)$ by $(1,\eta)$ advances $x$ by $a$ modulo one. For a nonzero character $k$, the scalar step $k(F+h)$ has mean $k(a+1/2)$ and a nonzero class sum, so the descent in §3 uses frequency four with an irrational mean.

In the one-phase physical controller let $h_i,h'_i$ be the respective interior values of $h(x)$ and $h(Rx)$ on interval $i$. On every closed branch of the first three physical coordinates $x,y_1,y_2$, require $y_3=1-b h_i$ and choose the target $y'_3=1-b h'_i$. These are literal branch choices with difference guards. At good $x$ on $c_2=0$, the compatible lift is $1$ where $h=0$ and $1-b$ where $h=1$. Successive generic edges share that lift, so every generic orbit lifts to a permitted path. Off the wall every generic letter is empty. The criterion in Proposition 4.1 therefore gives precisely the wall as the surviving parameters. In particular $c_1=\sqrt3/1000$ survives as does $c_1=0$.

The independent exact check found 12 one-letter factors and 23 two-letter factors at $c_1=0$ on the wall, with the same lists on $0<c_1<1/100$. One can reproduce the lists by tagging letters by interval and wraps in $y_1,y_2$. The interior $x$ wrap and lift bits are fixed by the interval. In each chart compute $x=\{c_1+j/2+2t\}$ and $y_1=\{-t-b\{x-a\}\}$. Intersect the strict $x$ interval and the strict source and target wrap tests. The bounds in $w$ have constant $K$ endpoints. Bounds in $t$ are affine over $K$ in $c_1$. For two letters add the second bounds pulled back by $t\mapsto t+\eta$ and $w\mapsto w+b(F+h)$ with their prescribed wraps. Pair each strict lower bound with each strict upper bound. The resulting parameter inequalities give the listed counts and the same tags throughout the interval.

For the hitting certificate at $c_1=0$, take phase $j=0$ and
$$
O_{\mathrm{inner}}=(1/9,1/6)\times(1/8,3/4).
$$
Start from its closed complement in phase zero and the full closed square in phase one. Intersect each rectangle with $[j/2+2t]$ in the respective closed $x$ intervals $[0,a]$, $[a,1/2]$, $[1/2,1]$. Their $w$ increments are $2b,b,0$. Translate by $(\eta,\text{increment})$ modulo one, allowing both torus seam representatives, and intersect with the closed avoidance set of the next phase. The exact union of rectangles first becomes empty after 209 steps. Endpoints can be stored in $1440^{-1}\mathbb Z[\sqrt2]$. The shift $t\mapsto t-c_1/2$ commutes with advancement and keeps the horizontal projection, transporting the inner box into
$$
O=(1/10,7/40)\times(1/8,3/4)
$$
for $0\le c_1<1/100$. Thus the same bound holds for $O$. Its closure lies in the chart $1/2-a<x<a$ with $x+a>1/2$ throughout this range, with zero $x,y_1,y_2$ wraps for the step. On the wall it witnesses a single tagged letter $u$ from the interior physical lift $1-b$ to the upper seam $1$. Its image $Qu$ consists of $\varnothing$ and the singleton target state. All consecutive generic letters compose with the prescribed lift. Every tested generic return ending in $u$ preserves that image. This is the finite test of Theorem 5.1 with $h=1$ and $H=209$.

For the mortal variant use $y'_3=0$ whenever $h_i=1,h'_i=0$, by taking literal displacement $b-1$ in that coordinate. All input guards still require $y_3=1-b$ or $1$. Writing $L_3=1-b$, the third-coordinate input and output pairs in the five intervals are
$$
(L_3,L_3),\quad (L_3,0),\quad (L_3,0),\quad (1,1),\quad (1,L_3).
$$
Both legal endpoint wraps in $x$ give seven projected branch labels. The adjacent intervals at $x=1-a$ each allow both endpoint wraps. Pull the closed horizontal intervals and third-coordinate source singletons back by the literal prefix sums. The counts of feasible projected words at lengths $1,2,3,4$ are $7,6,4,0$. The full $y_1,y_2$ branches can extend every feasible projected prefix by half-open wraps. This computation includes the physical cut and seam point intervals.

For the quantitative bound, take the seven projected labels and enumerate their $7^4$ words, intersecting each horizontal input interval with its own closed wrap domain before the pullback. In each coordinate take the largest lower bound minus the smallest upper bound of the pulled-back intervals. The minimum across words of the larger of the two gaps is $b$. This is an exact comparison in the basis $(1,\sqrt2)$ using the displayed pairs. For an actual four-step original block in the min-plus game, let $D_{
m loss}$ be its mean loss and $C_i(t)$ the sum of column $i$ deficits strictly before time $t$. The virtual diagonal profile in coordinate $j$ equals the actual projective profile plus $C_j(t)-C_0(t)$. A guard bound $l\le p_j\le u$ relaxes in the actual profile by at most $v_0(t)$ below and $v_j(t)$ above, by the column competitors for columns $0$ and $j$. Thus the virtual profile at that input is in $[l-C_0(4),u+C_j(4)]$. The total increase of width is at most $\sum_i C_i(4)=5D_{\rm loss}$. The measured gap forces $D_{\rm loss}\ge b/5$. A connector loses at least one. A consecutive auxiliary pair has gap one, which by the same deficit bound gives loss at least $1/5$. A block can pass between the original and auxiliary systems only through a connector. Therefore every four-step block loses at least $b/5$, giving $V\le-b/20=-a/80$.

The audit also replayed 256 positive steps in $K$ from $c_1=c_2=0$, $j=0$, $(t,w)=(1/7,2/7)$, including 128 inputs using $y_3=1$. It compared virtual and actual scores from a fixed auxiliary Alice phase with a prepended connector, checked all 120 assignments for each of three tested original matrices, and matched direct enumeration of Bob walks with the terminal minima on four prefixes. It separately tested the cover count and sheet bijection on 48 exact points. The all-real conclusions follow from the closed hitting and survival proofs.

## 8. Sources and scope

Tom Meyerovitch and Aidan Young pose Question 6.1 for primitive graph pairs with $K$-valued payoffs in *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1 (22 March 2026). Equation (6) minimizes over each full Bob response to an entire Alice walk. The theorem here decides equality at the assignment bound in the represented subclass and computes a strict upper bound below it in the mortal case. Exact subthreshold value and field membership, and the unrestricted questions in Q6.1, remain open here. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The vector proof adapts the closed hitting and assignment methods of #134 and the cut-class criterion of #138. The specialization to a given literal initial point in the vector model is a separate question. The results above use a free physical start, and the fixed Alice phase result concerns the asymptotic offline game. [Theory PR #134](https://github.com/the-omega-institute/trureturing-source-theories/pull/134) · [Theory PR #138](https://github.com/the-omega-institute/trureturing-source-theories/pull/138)

The source is *Finite closed-guard survival for quadratic vector step skew translations* (1 December 2026), `q61-multicoordinate-skew-theory-20261201/proof.txt`, SHA-256 `e8980ec2df7dc72d714d1fee946ac8a41add95fe800bd53590536e311dfb169f`. The independent audit, `q61-vector-skew-audit-20261201/audit.txt`, SHA-256 `ebdef185466641d5b30aedb756984d486cf1a06714397fb2712a3e95b7851fc2`, checks this exact proof and supplies the mixed-rank example and finite checks in §7. The scalar source checked by the audit is `q61-quadratic-step-cocycle-dichotomy.txt`, SHA-256 `2b20c627e078db319319e7cc8ae3a6e2e67bb48ad9824f7d0083f9fb127b8356`. The vector claims are repository-derived ordinary mathematics with independent mathematical audit. Formal coverage remains outstanding.

## 追加锚（本行以下为增补区）

## 9. Survival from a prescribed literal start

This appendix to the vector companion resolves the prescribed-start question raised in §8. It uses the closed physical input of §1, the flat cycle of §2, and the fixed-fibre Haar and language results of §§3–4. The example in §10 has two singular coordinates and distinguishes two literal starts with the same torus projection. [Theory PR #144](https://github.com/the-omega-institute/trureturing-source-theories/pull/144)

**定理 9.1（Prescribed literal closed-guard survival）.** For the input of §1 in every finite dimension $r$, prescribe the initial physical controller phase and a literal point $p_0\in[0,1]^{r+1}\cap K^{r+1}$. Existence of an infinite permitted path from this state is decidable. A positive answer has a finite certificate using an exact physical prefix and a stable subset image on the ensuing flat fibre. A negative answer yields a computable integer horizon at which every physical edge word from the prescribed state is infeasible, with all tests exact over $K$. On every permitted path from this start all physical points belong to $K^{r+1}$.

**Proof.** Every physical edge has horizontal displacement $\alpha$ minus an integer. Along every legal prefix the horizontal residue at time $n$ is $[x_0+n\alpha]$, where brackets denote reduction modulo one. Let $E$ be the finite exceptional set of §2, including the seam, step and transfer cuts, and preimages needed for the successor chart. For each $e\in E$ choose a representative in $K$ and compute the rational coefficients below.

$$
\alpha=a+b\sqrt2,\qquad e-x_0=A+B\sqrt2,\qquad
n=B/b,\qquad m=A-an .
$$

Here the four coefficients are rational and $b\ne0$. The hit equation $e-x_0=m+n\alpha$ has a solution with integer $m$ and nonnegative integer $n$ exactly when the displayed $m,n$ meet those conditions. An integer change of representative changes only $m$. Take $N_x=0$ if there are no hits and $N_x=1+\max n$ otherwise. This computes every exceptional time, including time zero. Guard and lift walls in other coordinates are handled by the later chart and compactness arguments.

Enumerate the original tagged edge words of length $N_x$ from the specified phase and literal point. Each step adds its prescribed displacement and tests its closed domain, guard and literal endpoint over $K$. This includes both available endpoint lifts of a seam and both adjacent whole-vector branches at an interior cut. If the list is empty, $N_x$ is already an infeasible horizon. Otherwise, for each endpoint compute the §2 flat coordinate $A$ by the $K$-affine charts, set $c=A$ and take cyclic phase $j=0$ there. Carry the physical phase and point as well. Different endpoints of the prefix can give different $c$. Every physical continuation from such an endpoint projects to the closed auxiliary relation at $c$, with flat coordinates $c+j\rho$ and horizontal residue outside $E$ at every time. With no flat coordinates $c$ is the empty tuple. With no singular coordinates the spatial chart uses just the circle coordinate $t$.

Fix such an endpoint and its $c$. Theorem 3.1 applies on this fixed fibre, including on a parameter wall. In its singular-character argument, each nonzero character $k$ gives an integer row $(0,k)V$ with nonzero cut-class sum. Multiplication over the $D$ base sheets reduces the obstruction to the scalar one at frequency $D$, with $D\beta$ still irrational. With no singular coordinates the irrational circle return supplies the base Haar law. Use the resulting hitting bound for the full closed auxiliary relation, and Proposition 4.1 for the exact generic factors and their recurrence. In particular any surviving physical tail at $c$ requires acceptance of every generic factor there. This necessity uses a stationary empirical limit of the paired physical and auxiliary tail, whose Haar marginal sees the generic factors even if the original tail lies on later guard walls.

Let $P$ consist of the physical phases equipped with complete lift bit vectors as in §4, and use the full powerset $Q=2^P$. Each letter is a set of tagged edges with exact guard and translation tests and with an indicated lift at both ends. Its subset action takes the union of all successors of the input subset. The shared endpoint tag identifies the literal point between consecutive edges. Each action is monotone and fixes $\varnothing$. For a word $w$ write $Qw$ for the set of images of all elements of $Q$. Rejection from $P$ is equivalent to $Qw=\{\varnothing\}$. The full powerset makes the singleton for any prescribed phase and lift available to the certificate.

On the fixed fibre interleave two searches. At round $i\ge1$ compute the generic factors of length $i$ and test for a rejected factor, and test the $i$-th candidate triple in an effective enumeration of $(u,O,H)$. The word $u$ has length $h\ge1$, the open box $O$ has $K$ endpoints in a single cyclic phase, and $H$ is a nonnegative integer. A valid triple passes all three tests below.

1. Verify charts and witness signs on the closure of $O$ through the end of $u$, including the successor reconstruction. After specializing $c$, keep the zero sign of each row that vanishes identically in the spatial chart. The nonconstant spatial tests of the witness have fixed strict signs on the box closure. These tests make $u$ the common letter word on $O$ and keep the available entry lifts and their affine reconstructions fixed there.
2. Verify that every full closed auxiliary path visits $O$ at some time $0\le k\le H$. Search for a length-$H$ auxiliary prefix avoiding $O$ at all its $H+1$ points, using all closed branches. The complement of $O$ is given by finitely many weak affine alternatives in its phase, with the other phases unrestricted. Every finite auxiliary prefix extends, so infeasibility is equivalent to the hitting bound.
3. Set $C=Qu$ and require $|C|\ge2$. In the complete generic list through length $2h+H$, require

   $$
   Cv=C\quad\text{for every generic factor }uv\text{ ending in }u
   \text{ with }2h\le |uv|\le 2h+H .
   $$

Each individual test terminates. For the generic lists use the finite chart and affine sign tests of §4 at the computed $c$, using strict signs for nonconstant spatial rows. For the box and hitting tests use finite affine feasibility over $K$. If a rejected generic factor exists, the first search finds one. If every generic factor is accepted, choose a nonempty generic $u$ minimizing $|Qu|$ among nonempty generic words. Its image contains the empty subset and at least one nonempty subset. For a generic $uv$ ending in $u$, write $uv=w u$. Since $Qw\subseteq Q$, we have $Q(uv)\subseteq Qu$, and minimality gives equality. Proposition 4.1 supplies the sign box, and Theorem 3.1 supplies its finite hitting bound. A successful triple therefore appears in the second search. The enumeration tests candidate triples directly and needs only the existence of a minimizer for termination.

For a successful triple, enumerate the literal physical prefixes from the endpoint at times $0\le k\le H$. At each projected entry in $O$ test readability of $u$ from its actual singleton $S$ for $h$ further edges. The test uses the closed physical updates. If there is an infinite physical continuation, it hits $O$ by $H$ and supplies a readable occurrence. To prove sufficiency, take a reached entry where $Su\ne\varnothing$. The chart checks give the same tagged subset $Su\in C$ at generic points of the box with that entry lift. Along such a generic orbit, after each chosen occurrence of $u$ ends, choose another beginning within the next $H$ steps, allowing a start at the end time itself. The occurrences are disjoint. The segment from the preceding start to the new end is one of the tested words $uv$. Its continuation $v$ acts on $C$ as a permutation because $C$ is finite and $Cv=C$. The permutation fixes the empty subset. The successive images of $Su$ stay nonempty, and every intervening prefix has nonempty image since the empty subset is absorbing. The finite branching tree of tagged paths on this generic orbit consequently has an infinite branch from the same initial singleton.

At a literal entry in $O$, all specialized rows supporting an entry seam or guard equality retain their zero sign on the chart. In particular, a bit selecting literal $1$ is available throughout that chart at the same $c$ whenever its coordinate is identically zero in the half-open representative. A transverse seam at entry would violate a required strict sign. The chosen entry lift thus gives a continuous affine map on the box. Take generic points at the same $c$ and cyclic phase tending to the actual entry, using this lift and the same physical phase. Choose an infinite physical path from each of them as above. In the product of closed physical cubes and finite phase and original edge labels, there is a convergent subsequence. For each time the edge label eventually agrees with its limit, and its closed guard and equality $p'=p+\delta$ hold at the limit. The limiting initial point is the required literal lift by continuity of the entry chart. At later times the limiting physical endpoints determine the lifts, including any new seams. Concatenation at the entry now gives an infinite path from the original prescribed start. The readability test is existential over the $h$-step traversals. The limit supplies a continuation from the entry itself.

There is an explicit infeasible horizon when every endpoint at time $N_x$ fails. For an endpoint with a successful triple but no readable entry, take $H+h$ additional steps. Any such prefix would project to an auxiliary prefix that hits $O$ by $H$, giving the missing traversal. For an endpoint with a rejected generic factor, take $u$ to be that factor, choose a witnessing sign box by §4, and compute its hitting bound by the same avoidance test. A prefix of length $H+|u|$ would visit this box in time to read the rejected word from a physical singleton. The uniform chart tests make this impossible at every point of the box. The resulting horizon is $N_x$ plus the maximum of these additional lengths over the finitely many endpoints. Its infeasibility can also be verified directly by enumerating all original closed edge words of that length from the fixed input. Finally, all points on any physical path from $p_0$ are obtained by successive addition of $K$-valued translations. $\square$

## 10. Two singular coordinates and a seam after nineteen steps

**命题 10.1（A late seam from a surviving literal start）.** There is an example with two flat and two singular coordinates and closed difference guards in which a prescribed $K$-valued start survives. After a three-step exceptional prefix, a chosen handoff reaches a singular seam at relative time $19$, with both literal lifts realized by infinite paths from that handoff. Changing only the initial lift of a different coordinate makes the original start infeasible in one step. The same immediate failure occurs for the alternate lift of that coordinate at the chosen handoff, at the same point of the auxiliary witness box.

**Proof.** Set $\alpha=\sqrt2-1$, $\beta=\alpha/4$, and use

$$
f(x)=(\mathbf 1_{[0,\alpha)}(x),\mathbf 1_{[0,1/2)}(x),
       \mathbf 1_{[0,1/3)}(x),0)
$$

in physical coordinates $(x,y_1,y_2,y_3,y_4)$. The three cut classes $\{0,\alpha\}$, $\{1/2\}$ and $\{1/3\}$ have totals $(0,1,1,0)$, $(0,-1,0,0)$ and $(0,0,-1,0)$. The flat directions are $y_1,y_4$ and the singular ones are $y_2,y_3$. With $R(x)=[x+\alpha]$ and $g(x)=x-\mathbf 1_{[\alpha,1)}(x)$ on $[0,1)$, the first flat step is $\alpha+g-g\circ R$ off the exceptional set, and the fourth vertical coordinate has zero mean and zero transfer. Use $z_1=[y_1+\beta g(x)]$, $z_4=[y_4]$ and $(w_1,w_2)=([y_2],[y_3])$. A unimodular change on the three base coordinates gives

$$
(A_1,A_2,t)=(x+2z_1,z_4,-z_1)\pmod1,\qquad
\rho=(1/2,0),\qquad \eta=-1/4+\alpha/2 .
$$

The increments follow from $\alpha^2=1-2\alpha$. Here $d=2$, the projection $x=[c_1+j/2+2t]$ has degree $v_0=2$ on each phase, and there are four sheets.

Take two physical phases $L,U$. In each phase permit every closed branch and wrap in $x,y_1,y_2,y_3$. The $L\to U$ edges require $y_4=0$ and add $1$ to $y_4$. The $U\to L$ edges require $y_4=1$ and subtract $1$ from $y_4$. These coordinate equality guards and the closed branch domains are difference guards. From a point with its phase's required $y_4$ lift one can choose an interval at its literal $x$ and take a valid wrap in each coordinate. The next point has its successor's required lift, giving survival from every such state.

Write $q=1-7\beta$. Prescribe phase $L$ and

$$
p_0=(1-\alpha,1/4,1/4,q,0).
$$

For $E=\{0,\alpha,1/2,1/3\}\cup R^{-1}\{0,\alpha,1/2,1/3\}$ the hit exponents are $0,1,2$ with residues $1-\alpha,0,\alpha$. The two noninteger rational cut classes are disjoint from the orbit of $0$. Thus $N_x=3$. At time $1$ the literal $x$ can be $0$ or $1$. At time $2$, $x=\alpha$ admits the vector on either adjacent interval. There are $2,2,4$ literal prefixes at lengths $1,2,3$, respectively. Let $\epsilon$ be $1$ for $x=0$ at time $1$ and $0$ for $x=1$. Let $\ell$ be $1$ for the left interval at time $2$ and $0$ for the right. The four endpoints are in phase $U$, with the following points and parameters.

$$
\begin{aligned}
p_3&=(2\alpha,\ 1/4+(\epsilon+\ell)\beta,\
      1/4+(1+\epsilon)\beta,\ q+\epsilon\beta,\ 1),\\
c_1&=(1-\alpha)/2+2(\epsilon+\ell)\beta,\qquad c_2=0 .
\end{aligned}
$$

Choose $\epsilon=\ell=0$. Its $j=0$ spatial entry lies strictly inside the box $O$.

$$
(t,w_1,w_2)=((1+5\alpha)/4,\ 1/4+\beta,\ q)
\ \in\ O=(3/4,4/5)\times(1/3,3/8)\times(1/5,3/10).
$$

On the box closure the source $x=c_1+2t-1$ lies in $(1/2,1)$ and the successor $x'=x+\alpha-1$ lies in $(0,1/3)$. The literal $y_1=1-t-\beta(x-1)$ is interior and unchanged by this step, and the interior singular coordinates are unchanged as well. The one-letter word $u$ on $O$ therefore consists of the two tagged edges between $a=(L,\mathbf 0)$ and $b=(U,e_{y_4})$, where $e_{y_4}$ selects literal $1$ in the fourth vertical coordinate only. The half-open $y_4=0$ row is identically zero on the fixed fibre. Throughout this fibre every generic letter induces the same swap of $a,b$, with its own physical branch and wrap tags. The other lift bits are zero at generic points, and the other states have no successors. Thus $C=\{\varnothing,\{a\},\{b\},\{a,b\}\}$ and $Cv=C$ for every generic continuation $v$, in particular every tested return. Theorem 3.1 supplies a hitting bound for $O$. The chosen handoff starts inside $O$ with singleton $\{b\}$, which reads $u$ with image $\{a\}$.

The handoff lies on a nongeneric orbit. At relative source times $n=0,\ldots,18$, the condition $\{(2+n)\alpha\}<1/3$, where braces denote fractional part, holds exactly at

$$
1,\ 3,\ 6,\ 8,\ 13,\ 15,\ 18 .
$$

The seventh increment sends the $y_3$ residue to zero at time $19$. At that time the horizontal residue is $21\sqrt2-29$. The source $y_3$ on the last edge is $1-\beta$, so the closed updates with wraps $0$ and $1$ give literal endpoints $1$ and $0$, respectively. To see both as limits in the proof of Theorem 9.1, approach the entry by generic points at the same $c$ with $w_2<q$ and with $w_2>q$. Sufficiently close points follow the same horizontal steps through relative time $19$. On the lower side the last update gives $y_3$ below $1$ without wrapping and tends to $1$. On the upper side the update wraps and tends to $0$. Both sides have infinite continuations from their entry tag $b$, so the two compact limits give full paths from the chosen literal handoff and can be joined to its original three-edge prefix.

Changing only $y_4$ from $0$ to $1$ in $p_0$ while keeping phase $L$ gives no outgoing edge. At the chosen handoff, changing only $y_4$ from $1$ to $0$ while keeping phase $U$ likewise gives no outgoing edge. Both changes preserve the torus point. The latter preserves the very same entry in $O$ and has empty singleton image under $u$, even though the stable $C$ is the same. $\square$

## 11. Assignment threshold, provenance and verification

The prescribed-start theorem concerns tight survival from the specified literal state. The closed assignment-threshold conclusion is Theorem 6.1. Its difference-guard synthesis uses $r+2$ complete Bob states, primitive Alice connectors, actual zero initial scores and both Bob endpoints free. For existing complete-Bob primitive games the threshold decision requires an effective path-preserving representation by the §1 model of the entire tight relation on the compact centered score set after the assignment potential is applied. In these settings global tight survival gives equality with the mean-assignment bound from each fixed Alice phase, and global tight mortality gives a computable strict gap. A prescribed-start failure alone only bounds the length of a tight prefix from that state. A bounded-cost prefix can access a surviving tight tail, and sup-norm nonexpansiveness of min-plus compositions bounds the effect of a change of initial scores independently of the horizon. Exact subthreshold values and field membership, the representation of arbitrary polyhedral guards by that difference-guard synthesis, and the unrestricted primitive-pair questions remain open in this treatment. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

Codex prepared this appendix using the Theory writing and intake skills. The mathematical sources are *Prescribed algebraic starts for the quadratic vector-step closed skew model*, 1 December 2026, research file *q61-vector-skew-prescribed-start.txt*, SHA-256 42a71c1a7d8900a71d54d991475854eca8cb9c099c85ea22b24a78a96409875f, and the independent audit in *q61-vector-prescribed-start-audit-20261201/audit.txt*, SHA-256 31aeed4e6f06029ef5d696f73e97b86c3cb63fc1e61c06fa92ffd6e441a7e392. The audit supplies the interleaving argument and the example. The horizon formula here also uses the rejected word's witness box to bound a failing prefix directly. An exact rational-basis replay checked the exceptional exponents, the four handoffs, the box and successor charts, the seam times and lifts, and both one-edge failures. These are repository-derived mathematical results with independent audit. Formal coverage remains outstanding. The vector dependency is pinned at merge commit ff613f80c9458fd379b983cd6956da2937ea05b7. [Theory PR #144](https://github.com/the-omega-institute/trureturing-source-theories/pull/144)

## 追加锚（本行以下为增补区）
