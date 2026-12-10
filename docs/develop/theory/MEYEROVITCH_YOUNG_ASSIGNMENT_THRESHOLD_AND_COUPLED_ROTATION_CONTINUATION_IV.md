# Meyerovitch–Young assignment thresholds and coupled rotations, continuation IV

This volume continues the analysis of the original primitive-graph offline game. Section 194 develops the two synchronized product thresholds, equilibrium of the physical word weights and the associated binary testing exponent. [Continuation III](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_III.md)

## 194. Gibbs laws, decidable product-floor equality and matched testing for every primitive pair

This append follows §193 at Theory revision `c4643c87c452d22f73e199c5bd49ccd0b5d2461b`. It treats arbitrary finite primitive directed multigraphs with their actual edge identities and finite real payoffs. Exact algorithms below assume payoffs in $K=\mathbb Q(\sqrt2)$ with its positive real embedding. All logarithms are natural.

### 194.1. The original offline game and finite pressure intervals

We follow the displayed finite-game definition immediately before Meyerovitch and Young's equation (6). Alice chooses $w\in\mathcal W_n(H)$ first. Bob knows the whole word and chooses $q\in\mathcal W_n(G)$. Both starts and both terminal vertices are free. Thus

$$
F(w)=\min_{q\in\mathcal W_n(G)}\sum_{t=1}^n P(q_t,w_t),\qquad
V_n=\max_{w\in\mathcal W_n(H)}F(w),\qquad
V=\lim_{n\to\infty}\frac{V_n}{n}.
\tag{194.1}
$$

Equation (6) is this limiting normalized value. It does not assert $V_n=nV$. The preceding source prose puts Bob in $H$, whereas its displayed formula puts him in $G$, consistently with $P:\mathcal E_G\times\mathcal E_H\to\mathbb R$. We use the displayed formula. [Original §4 and equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)

Let $X$ be Alice's one-sided edge shift, with shift $T$. Its invariant laws have unique two-sided stationary extensions. Choose positive common connecting lengths $a$ for $H$ and $b$ for $G$. Put

$$
M=\max|P|,\quad \Omega=\max P-\min P,\quad C=b\Omega,\quad
D=aM+2C,\quad H_0=\log|\mathcal E_H|.
$$

Set $F(\varepsilon)=0$. For each real $\beta$ define

$$
Z_n(\beta)=\sum_{w\in\mathcal W_n(H)}e^{\beta F(w)},\qquad
g_n(\beta)=\log Z_n(\beta),\qquad Z_0(\beta)=1.
$$

**Lemma 194.1 (Physical splicing and signed pressure enclosures).** Every lawful concatenation satisfies

$$
0\le F(uv)-F(u)-F(v)\le C.
\tag{194.2}
$$

For every $\beta\in\mathbb R$, the limit $\mathcal P(\beta)=\lim_n g_n(\beta)/n$ exists. At each $n\ge1$ it lies in the explicit interval

$$
\frac{g_n(\beta)-|\beta|D}{n+a}
\ \le\ \mathcal P(\beta)\ \le\
\frac{g_n(\beta)+|\beta|C}{n}.
\tag{194.3}
$$

The interval width is at most $[a(H_0+|\beta|M)+|\beta|(C+D)]/n$. Exact finite Bob dynamic programming and enclosing exponential and logarithmic arithmetic therefore approximate $\mathcal P(\beta)$ effectively for $K$ payoffs and computable $\beta$.

*Proof.* Splitting any one Bob response gives the lower inequality in (194.2). For the upper, take optimal responses to $u$ and $v$. If $|v|\ge b$, replace the first $b$ edges of the second response by a bridge from the first response's terminal vertex to its vertex at time $b$. The increase is at most $b\Omega$. If $|v|<b$, extend the first response by any legal $|v|$-edge continuation. Its excess over the free optimum for $v$ is at most $|v|\Omega$. These are full lawful Bob walks.

Writing $B=|\beta|C$, unique splitting of Alice words gives $Z_{n+m}\le e^B Z_nZ_m$. Subadditivity of $g_n+B$ proves existence of the finite limit. Insert fixed $a$-edge Alice bridges between $k$ freely chosen length-$n$ words. Reading the blocks at their fixed positions recovers the input words, so the construction is injective. The total payoff differs from the sum of block payoffs by at most $(k-1)D$. For $\beta\ge0$ use the lower payoff bound. For $\beta<0$ use the upper payoff bound. In either case

$$
Z_{kn+(k-1)a}(\beta)\ge e^{-(k-1)|\beta|D}Z_n(\beta)^k.
$$

Taking $k\to\infty$ proves the lower endpoint in (194.3). Subadditivity proves the upper endpoint. Finally $g_n\le n(H_0+|\beta|M)$ gives the width bound. Each Bob update preserves its physical vertex and minimizes over legal incoming edges, so it computes the minimum in (194.1) exactly. $\square$

Prescribing a Bob start changes $F(w)$ by a quantity in $[0,C]$, by the same initial-segment replacement. For a prescribed Alice start, prepend a fixed $a$-edge bridge to each free-start word. The map is injective and changes its score by at most $aM+C$. At the same length the restricted partition sum lies below the free one. These comparisons preserve limiting pressure and game value for every prescribed pair of starts, with terminal vertices free. The stationary laws below live on $X$, rather than on a start-conditioned ensemble.

### 194.2. A short construction of the invariant Gibbs law

For an invariant probability $\eta$, write $f_n(x)=F(x_0\cdots x_{n-1})$. Integrating (194.2) proves

$$
\mathcal A(\eta)=\lim_n\frac1n\int f_n\,d\eta,\qquad
0\le\mathcal A(\eta)-\frac1n\int f_n\,d\eta\le\frac Cn.
\tag{194.4}
$$

Thus $\mathcal A$ is continuous and affine on the compact space of invariant laws.

**Theorem 194.2 (Gibbs construction and unique signed finite-temperature equilibrium).** For every fixed real $\beta$, there is a unique invariant equilibrium law $\mu_\beta$. It is ergodic and satisfies, with $K_\beta\ge1$ independent of $n$ and $w$,

$$
K_\beta^{-1}\le
\mu_\beta([w])\exp\{n\mathcal P(\beta)-\beta F(w)\}
\le K_\beta
\qquad(w\in\mathcal W_n(H)).
\tag{194.5}
$$

More precisely,

$$
\mathcal P(\beta)=\max_{\eta\ {
m invariant}}
\{h(\eta)+\beta\mathcal A(\eta)\},\qquad
\mathcal P'(\beta)=\mathcal A(\mu_\beta).
\tag{194.6}
$$

The map $\beta\mapsto\mu_\beta$ is weakly continuous. The construction and uniqueness hold at zero and at negative temperatures as well as at positive temperatures.

*Proof.* Fix $\beta$, abbreviate $\mathcal P(\beta)=p$, and put $B=|\beta|C$. Equation (194.3) gives $np-B\le g_n\le np+ap+|\beta|D$. Since $|p|\le H_0+|\beta|M$, choose $L\ge1$ so that

$$
L^{-1}\le e^{-np}Z_n\le L\qquad(n\ge0).
\tag{194.7}
$$

Give length-$N$ words their actual finite law $e^{\beta F(w)}/Z_N$, and extend each word by a chosen lawful infinite tail. Call the resulting measure $\nu_N$. A weak limit of $N^{-1}\sum_{i=0}^{N-1}(T^i)_*\nu_N$ is invariant, since shifting the average changes its total variation by at most $2/N$.

Fix a length-$n$ word $w$ at offset $i$ and put $k=N-i-n\ge0$. Splitting into prefix, $w$, and suffix bounds its $\nu_N$ probability above by

$$
e^{\beta F(w)+2B}\frac{Z_iZ_k}{Z_N}
\le L^3e^{2B}e^{\beta F(w)-np}.
$$

If $i,k\ge a$, take arbitrary words of lengths $i-a$ and $k-a$ and insert two fixed $a$-edge bridges around $w$. Choose a fixed endpoint when an arbitrary word is empty. The two free words occupy known positions, so this map is injective. Four uses of (194.2) give the lower bound

$$
e^{\beta F(w)-|\beta|(2aM+4C)}\frac{Z_{i-a}Z_{k-a}}{Z_N}
\ge L^{-3}e^{-|\beta|(2aM+4C)-2ap}e^{\beta F(w)-np}.
$$

For fixed $n$, the proportion of offsets outside these bounds tends to zero. The inequalities pass to each invariant weak limit on clopen cylinders and prove (194.5).

This Gibbs law is ergodic. For lawful words $u,v$, insert one fixed $a$-edge bridge $g$. The Gibbs bounds and (194.2) give

$$
\mu([u]\cap T^{-(|u|+a)}[v])
\ge\mu([ugv])\ge\kappa\mu([u])\mu([v]),\qquad
\kappa=\min\{1,K_\beta^{-3}e^{-ap-|\beta|D}\}>0.
\tag{194.8}
$$

Summing over distinct pairs extends this bound to unions of fixed-length cylinders. If an invariant set and its complement both had positive measure, approximate them by such unions. Their intersection after the indicated shift has measure bounded above by the approximation errors, by invariance, while (194.8) gives a positive lower limit. This contradiction proves ergodicity.

Let $H_n(\eta)$ be the length-$n$ block entropy and $D_n(\eta\Vert\mu)$ the block relative entropy. Taking logarithms in (194.5) yields

$$
\left|D_n(\eta\Vert\mu)+H_n(\eta)+\beta\int f_n\,d\eta-np\right|
\le\log K_\beta.
\tag{194.9}
$$

Divide by $n$ and use nonnegativity of relative entropy to obtain the variational upper bound. Taking $\eta=\mu$ gives equality. If another invariant $\eta$ attains equality, then $H_n(\eta)\ge nh(\eta)$ and (194.4) imply $D_n(\eta\Vert\mu)\le\log K_\beta+|\beta|C$ for every $n$. Binary coarse graining gives, for every finite cylinder union $U$,

$$
\eta(U)\log\frac1{\mu(U)}\le\log K_\beta+|\beta|C+\log2.
$$

Approximate open sets by finite cylinder unions and use outer regularity. This bound implies $\eta\ll\mu$. Birkhoff averages of the countably many cylinder indicators equal their $\mu$ means on one $\mu$-full, hence $\eta$-full, set. Integration using invariance of $\eta$ gives $\eta([w])=\mu([w])$ for every cylinder. Thus $\eta=\mu$. Uniqueness also shows that the full sequence of averaged finite laws converges to $\mu_\beta$.

Entropy is upper semicontinuous on a finite-alphabet edge shift. Compactness, uniqueness, and continuity of $\mathcal A$ therefore give $\mu_{\beta+t}\to\mu_\beta$. For $t>0$, variational comparison gives

$$
\mathcal A(\mu_\beta)\le
\frac{\mathcal P(\beta+t)-\mathcal P(\beta)}t
\le\mathcal A(\mu_{\beta+t}).
$$

The reversed comparison handles $t<0$ and proves differentiability. $\square$

This construction is a direct finite-alphabet instance of almost-additive thermodynamic formalism. Here the cylinder variation of each $\beta f_n$ is zero and its almost-additive error is at most $|\beta|C$. For the broader theory see Anna Mummert, *The thermodynamic formalism for almost-additive sequences*, DCDS 16(2) (2006), 435–454, [DOI 10.3934/dcds.2006.16.435](https://doi.org/10.3934/dcds.2006.16.435). The proof above supplies the Gibbs and uniqueness steps used here.

### 194.3. Exact physical periods and the joint product floor

For a closed Alice word $u$ of length $d$, let $B_u(j,j')$ be the minimum total payoff of a Bob walk from $j$ to $j'$ over that entire word. Set an entry to $+\infty$ when its endpoints are infeasible. Define $r(u)=\lim_m F(u^m)/(md)$.

**Lemma 194.3 (Whole-word periodic certificates).** The rate $r(u)$ is the minimum cycle mean of $B_u$, divided by $d$. It belongs to $K$ for $K$ inputs and is exactly computable. Closing any length-$n$ Alice word $w$ by an $a$-edge bridge gives a closed word $u$ with

$$
\left|(n+a)r(u)-F(w)\right|\le aM+2C.
\tag{194.10}
$$

Moreover $V$ exists, equals $\sup_u r(u)$, and equals $\max_\eta\mathcal A(\eta)$.

*Proof.* The support of $B_u$ is the Boolean $d$th power of Bob's primitive adjacency, hence is primitive. A minimizing length-$m$ macro path decomposes into directed cycles and a residual simple path. Removing that bounded residual gives the minimum-cycle-mean lower bound up to $O(1)$. Repeating a minimizing cycle and taking a terminal fragment gives the reverse bound. This proves the formula for $r(u)$ with $O(1/m)$ normalized error. Primitive macro connectors handle each prescribed Bob start. In $K$, finite minima, sums and division by cycle lengths stay in $K$.

Iterating (194.2) on $u^m$ gives $F(u)\le d r(u)\le F(u)+C$. Also $|F(u)-F(w)|\le aM+C$, proving (194.10). The inequality $V_{n+m}\le V_n+V_m+C$ gives existence of $V$. Repeating a closed $u$ at all horizons, with bounded terminal fragments, gives $V\ge r(u)$. Closing maximizing words and using (194.10) gives the reverse supremum equality. Finally, for $\beta>0$,

$$
\beta V_n\le g_n(\beta)\le\beta V_n+nH_0.
$$

Take $n\to\infty$, then $\beta\to\infty$, and use (194.6). The entropy bound $0\le h(\eta)\le H_0$ proves $V=\max_\eta\mathcal A(\eta)$. $\square$

Form the actual synchronized product $J=G\times H$. Its vertices are $(j,i)$ and its edges are pairs $(f,e)$ of physical Bob and Alice edges, with weight $P(f,e)$. It is primitive. Let $a_*$ be its minimum cycle mean. Subtract $a_*$ and take shortest-path distances $d$ from a new source with zero arcs to every product vertex. There are no negative cycles. Thus the exact reduced costs satisfy

$$
c(f,e)=P(f,e)-a_*+d(\operatorname{src}(f,e))-d(\operatorname{dst}(f,e))\ge0.
\tag{194.11}
$$

Put $R=\max d-\min d$. Let $J_0$ retain every product vertex and just the zero-$c$ edges, labelled by their actual Alice edge $e$. Let $\mathcal L_0$ consist of labels of its finite paths with all starting and terminal vertices allowed. Let $Y_0$ be the two-sided projection of its bi-infinite paths. We distinguish $\mathcal L_0$ from $\mathcal L(Y_0)$ because finite zero paths can be transient.

**Theorem 194.4 (Decidable equality at the exact field-valued floor).** One has $a_*\in K$ and $V\ge a_*$. The following conditions are equivalent:

1. Every lawful finite Alice word belongs to $\mathcal L_0$.
2. $Y_0$ is the full two-sided Alice edge shift.
3. $V=a_*$.
4. $|F(w)-a_*|w||\le R$ for every lawful finite Alice word.
5. Every closed Alice word has $r(u)=a_*$.

An exact subset search decides these conditions. If they fail, it supplies a lawful word $w$ of length $1\le L\le |V_H|2^{|V_G|}$ and a closed physical Alice word $u$ of length $L+a$ such that

$$
r(u)\ge a_*+\frac{\gamma}{L+a}>a_*,\qquad
\gamma=\min\{c(f,e):c(f,e)>0\}.
\tag{194.12}
$$

A second closed Alice word has rate exactly $a_*$. All these are original offline rates with free terminal vertices, also after prescribing starts.

*Proof.* Finite simple-cycle comparison computes $a_*$ exactly in $K$, and shortest-path arithmetic computes (194.11) there. For any joint walk, telescoping gives its payoff as $na_*+\sum c+d(\mathrm{end})-d(\mathrm{start})$. Hence $F(w)\ge na_*-R$. A minimum-mean product cycle projects to a closed Alice word $u_*$ and a compatible periodic Bob response of rate $a_*$. Nonnegativity of $c$ prevents any Bob response from having a smaller limiting rate. Thus $r(u_*)=a_*$ and $V\ge a_*$.

If every finite word has a zero lift, the same telescope gives $F(w)\le na_*+R$, proving condition 4 and hence conditions 3 and 5. For any two-sided Alice path, choose zero lifts of its central blocks of growing length. Compactness of the finite product alphabet gives a compatible bi-infinite zero lift. This proves condition 2 from condition 1. Conversely every lawful finite Alice word extends two-sided, so condition 2 implies condition 1.

If a lawful $w$ of length $L$ has no zero lift, every Bob lift of it uses an edge with reduced cost at least $\gamma>0$. Close $w$ by an $a$-edge Alice bridge and repeat the resulting $u$. In every response to $u^m$, the $m$ disjoint copies of $w$ each force that cost. All other reduced costs are nonnegative. Therefore

$$
F(u^m)\ge m(L+a)a_*+m\gamma-R.
$$

This proves (194.12), contradicting either condition 3 or condition 5. It also proves the implication from condition 4. Endpoint replacement and initial Alice connectors preserve the rates.

Here is the terminating test, including its failed-word certificate. For each initial Alice vertex $i$, start at $(i,V_G)$. At a physical Alice edge $e:i\to i'$, update

$$
(i,S)\longmapsto
\left(i',\{j':\exists j\in S,\ \exists f:j\to j',\ c(f,e)=0\}\right).
\tag{194.13}
$$

Search the reachable states by breadth first search. There are at most $|V_H|2^{|V_G|}$ states. An empty subset occurs exactly when its trace is a lawful word without a zero lift. A shortest trace has length at most this state bound. If no empty subset is reachable, the complete reachable transition table certifies condition 1. This search keeps transient zero paths and uses all Bob starts. It chooses no Bob path before the complete Alice word is known. $\square$

The equality branch outputs the exact original value $a_*\in K$. The failure branch outputs two exact periodic rates and the explicit positive field gap in (194.12). The subset graph can be exponential in Bob's vertex count. No polynomial bound in the original input size is asserted.

### Space complexity of the lower equality test

The equality $V=a_*$ is PSPACE-complete for explicit finite primitive inputs with payoffs in $K$. The upper bound uses the subset states already described. A state consists of one Alice vertex and a bit vector of possible Bob vertices. A shortest path to an empty subset has length at most $|V_H|2^{|V_G|}$. Guess such a path and maintain its length and current state in polynomial space. All field comparisons in the transition relation use polynomial space. The identities $mathrm{NPSPACE}=mathrm{PSPACE}$ and $mathrm{coPSPACE}=mathrm{PSPACE}$ give a deterministic polynomial-space decision for equality.

For hardness take an ordinary finite nondeterministic automaton on an alphabet $\Sigma$, with state set $Q$, initial set $I$ and accepting set $J$. NFA universality is PSPACE-complete. Use one Alice vertex with a distinct loop for each symbol of $\Sigma$ and for two fresh symbols `#` and `@`. Make Bob's graph the complete directed graph on $Q$ with loops. For a symbol in $\Sigma$, assign payoff zero exactly to the corresponding NFA transitions. At `#` assign payoff zero exactly to transitions from $J$ to $I$. At `@` give every paired edge payoff zero. Assign payoff one to every remaining paired edge. Both physical graphs are primitive, and the `@` loop forces $a_*=0$.

If the NFA is universal, split any Alice word at occurrences of `@`. Within each segment, split at occurrences of `#`. Each ordinary block, including an empty block, has an accepting path. Join these paths at `#` using the zero edges from $J$ to $I$, and join the segments at `@` using its complete zero support. This is a legal zero-payoff Bob lift of the whole word. If the NFA rejects a word $u$, the physical concatenation of `#`, $u$ and `#` has no zero lift, since its ordinary block would have to run from $I$ to $J$. Thus NFA universality is equivalent to $V=a_*=0$. The construction has polynomial size and uses only payoffs zero and one. In the hard instances Bob still chooses one legal response after seeing the complete Alice word.

This normalized floor case is a direct universality reduction. For related threshold reductions with general integer payoffs, see §62 of the first continuation and the minimum-product classification of Daviaud, Guillon and Merlet. [NFA universality](https://arxiv.org/abs/1702.03961) · [Minimum-product classification](https://arxiv.org/html/1612.02647v2#Thmtheorem6)

### 194.4. The exact sofic ground face at negative temperature

**Theorem 194.5 (Minimizing laws and exact negative-temperature ground entropy).** For every invariant Alice law $\eta$, interpreted through its two-sided extension,

$$
\mathcal A(\eta)=a_*\quad\Longleftrightarrow\quad\eta(Y_0)=1.
\tag{194.14}
$$

In particular $\min_\eta\mathcal A(\eta)=a_*$. As $t\to+\infty$,

$$
\mathcal P(-t)+t a_*\ \downarrow\ h_{\rm top}(Y_0).
\tag{194.15}
$$

Every weak accumulation point of $\mu_{-t}$ is a maximal-entropy invariant law on $Y_0$. For $K$ inputs, a finite integer labelled-graph computation gives $h_{\rm top}(Y_0)=\log\rho$ exactly, with $\rho\ge1$ an explicitly specified algebraic integer.

*Proof.* Zero lifts bound every score on $Y_0$ within $R$ of $na_*$, proving sufficiency in (194.14). For necessity, take any lawful word $w\notin\mathcal L_0$ of length $L$. In a fixed Bob lift of a length-$n$ Alice block, every contained occurrence of $w$ uses a positive reduced edge. Each edge belongs to at most $L$ such occurrences. Therefore, with $N_w$ counting all contained occurrences,

$$
F(x_0\cdots x_{n-1})-na_*
\ge\frac{\gamma}{L}N_w(x_0\cdots x_{n-1})-R.
$$

Integrate and divide by $n\to\infty$. Invariance gives

$$
\mathcal A(\eta)-a_*\ge\frac{\gamma}{L}\eta([w]).
\tag{194.16}
$$

If $\mathcal A(\eta)=a_*$, every word outside $\mathcal L_0$ has zero cylinder mass. The compactness argument in Theorem 194.4 identifies paths all of whose blocks lie in $\mathcal L_0$ with $Y_0$. This proves necessity, including transient zero components. The projected minimum-mean product cycle makes $Y_0$ nonempty and supplies a minimizing law.

Let $h_-=\max_{\mathcal A=a_*}h=h_{\rm top}(Y_0)$. The variational principle gives

$$
\mathcal P(-t)+ta_*=
\max_\eta\{h(\eta)-t(\mathcal A(\eta)-a_*)\}\ge h_-.
$$

The right side is nonincreasing in $t$. For its optimizer, $t(\mathcal A(\mu_{-t})-a_*)\le H_0-h_-$. Every accumulation point therefore minimizes $\mathcal A$. Upper semicontinuity of entropy gives the upper limit $h_-$ and shows that every such limit has entropy $h_-$.

For the exact entropy computation, retain product vertices reachable from a directed cycle and from which a directed cycle is reachable in $J_0$. This keeps precisely the bi-extensible part, including bridges between cyclic components. Label its edges by the physical Alice edges and determinize with subsets of Bob vertices, starting with every permitted Alice vertex and its permitted Bob subset. Keep all reachable nonempty subsets. Each state has at most one successor per physical Alice edge. The integer adjacency entry counts the distinct physical edge labels taking one state to another. This right-resolving presentation counts words without counting their different Bob lifts. Its reachable recurrent blocks have spectral radii whose maximum $\rho$ gives the language growth and hence $h_{\rm top}(Y_0)=\log\rho$. Exact field comparisons construct $J_0$, and an integer characteristic polynomial and root isolation specify $\rho$. $\square$

At positive temperature the analogous general variational conclusion is

$$
\mathcal P(t)-tV\ \downarrow\
\max_{\mathcal A(\eta)=V}h(\eta).
\tag{194.17}
$$

The same compactness proof applies with $V-\mathcal A$ in place of $\mathcal A-a_*$. It selects maximal-entropy maximizing laws along accumulation subsequences. Unlike (194.15), (194.17) does not supply a finite sofic presentation or an exact entropy algorithm for the maximizing face of an arbitrary pair.

### 194.5. Decidable strict convexity and testing actual stationary laws

**Theorem 194.6 (Global pressure rigidity).** The following conditions are equivalent: $V=a_*$, pressure is affine on a nontrivial interval, pressure is affine on all of $\mathbb R$, and $\mu_{\beta_0}=\mu_{\beta_1}$ for some distinct real temperatures. In this case

$$
\mathcal P(\beta)=h_{\rm top}(X)+\beta a_*,
$$

and every temperature gives the same unique maximal-entropy law on $X$. Otherwise $V>a_*$, pressure is strictly convex on the entire real line, and every two distinct temperatures have distinct invariant laws. For $K$ inputs the subset algorithm (194.13) decides which alternative holds.

*Proof.* At the floor, Theorem 194.4 bounds every $F(w)-a_*|w|$ uniformly. Summing the exponential weights proves the displayed affine formula, and (194.6) identifies every equilibrium as the unique maximal-entropy law.

If pressure is affine between $\beta_0<\beta_1$, an optimizer at an interior temperature optimizes at both endpoints. Uniqueness gives a common equilibrium law. Whenever two temperatures have a common law, divide their Gibbs bounds to obtain

$$
|F(w)-v|w||\le
\frac{\log K_{\beta_0}+\log K_{\beta_1}}{\beta_1-\beta_0},\qquad
v=\frac{\mathcal P(\beta_1)-\mathcal P(\beta_0)}{\beta_1-\beta_0}.
\tag{194.18}
$$

Every closed-word rate then equals $v$. The product-cycle word $u_*$ fixes $v=a_*$. Theorem 194.4 yields $V=a_*$. A convex function which fails strict convexity has an affine interval, so these implications prove the dichotomy. The two periodic rates in (194.12) certify the strict branch. $\square$

**Theorem 194.7 (Exact matched Bayes exponent for invariant cylinder observations).** Fix $\beta_0<\beta_1$ and positive fixed priors $\pi_0+\pi_1=1$. Observe the first $n$ actual Alice edges under either $\mu_{\beta_0}$ or $\mu_{\beta_1}$. Their optimal binary Bayes error is

$$
E_n=\sum_{w\in\mathcal W_n(H)}
\min\{\pi_0\mu_{\beta_0}([w]),\pi_1\mu_{\beta_1}([w])\}.
$$

For $\beta_s=(1-s)\beta_0+s\beta_1$, one has the exact limit

$$
\lim_{n\to\infty}-\frac1n\log E_n
=\max_{0\le s\le1}
\bigl[(1-s)\mathcal P(\beta_0)+s\mathcal P(\beta_1)-\mathcal P(\beta_s)\bigr].
\tag{194.19}
$$

It is positive exactly when $V>a_*$. For $K$ payoffs and computable temperatures it is an effectively approximable real, using (194.3) and a finite mesh in $s$.

*Proof.* Write the bracket in (194.19) as $C_s$. The Gibbs bounds show that $\sum_w\mu_{\beta_0}([w])^{1-s}\mu_{\beta_1}([w])^s$ has logarithmic rate $-C_s$. The inequality $\min\{x,y\}\le x^{1-s}y^s$ gives the error exponent lower bound $\max_s C_s$.

In the strict branch $C_s$ is strictly concave, vanishes at the endpoints, and has its unique maximum at $s_*\in(0,1)$. Put $\beta_*=\beta_{s_*}$ and $v=[\mathcal P(\beta_1)-\mathcal P(\beta_0)]/(\beta_1-\beta_0)$. Differentiability gives $\mathcal P'(\beta_*)=v$. Under $\mu_*:=\mu_{\beta_*}$, the Gibbs bounds give, for real $t$,

$$
\lim_n\frac1n\log\mathbb E_{\mu_*}e^{t f_n}
=\mathcal P(\beta_*+t)-\mathcal P(\beta_*).
$$

Exponential Markov bounds at small positive and negative $t$, using the derivative at zero, imply $\mu_*(|f_n/n-v|\le\delta)\to1$ for every $\delta>0$. On this typical set, division of Gibbs estimates gives, for $i=0,1$,

$$
\pi_i\mu_{\beta_i}([w])\ge
\frac{\pi_i}{K_{\beta_i}K_{\beta_*}}
e^{-n(C_{s_*}+|\beta_i-\beta_*|\delta)}\mu_*([w]).
$$

Sum the minimum over the typical set and let $\delta\downarrow0$. This gives the matching exponent upper bound. In the affine branch both laws coincide, so $E_n=\min\{\pi_0,\pi_1\}$ and the exponent is zero. Finally $|\mathcal P(\beta)-\mathcal P(\beta')|\le M|\beta-\beta'|$. Thus $C_s$ is Lipschitz with constant at most $2M|\beta_1-\beta_0|$, and the finite pressure intervals and a mesh approximate its maximum. $\square$

These hypotheses are the actual invariant cylinder laws. Their likelihood ratio satisfies

$$
\log\frac{\mu_{\beta_1}([w])}{\mu_{\beta_0}([w])}
=(\beta_1-\beta_0)F(w)-n[\mathcal P(\beta_1)-\mathcal P(\beta_0)]+O(1),
$$

uniformly in the word and horizon. The prior adds the constant $\log(\pi_1/\pi_0)$. The exact likelihood test therefore has a uniformly bounded ambiguity band in the payoff threshold, or $O(1/n)$ in the normalized payoff. This does not identify these cylinders with the finite laws $e^{\beta F(w)}/Z_n$ used to construct them. Nor does an exponential-rate formula determine a sharp testing prefactor.

### 194.6. Exact equality at the synchronized product ceiling

Let $b_*$ be the maximum cycle mean of the same synchronized product. For exact $K$ payoffs, shortest-path arithmetic after subtracting the payoffs from $b_*$ gives a vertex potential $d_+$ and nonnegative reduced costs

$$
c_+(f,e)=b_*-P(f,e)+d_+(\operatorname{src}(f,e))-d_+(\operatorname{dst}(f,e)).
$$

Call an Alice edge $e$ safe if $c_+(f,e)=0$ for every Bob edge $f$. Write $X_+$ for the two-sided shift of the safe Alice subgraph. Take a primitive exponent $B$ such that Bob can join any two vertices at every length at least $B$. Let $U(w)$ count unsafe edges in $w$ and, when any reduced cost is positive, let $\gamma_+$ be the least positive one. Then for a length-$n$ Alice word with free-endpoint Bob,

$$
\frac{\gamma_+}{B+1}U(w)-\operatorname{osc}(d_+)
\le nb_*-F(w)
\le \bigl(\max c_+\bigr)U(w)+\operatorname{osc}(d_+).
$$

The left inequality follows by choosing unsafe positions greedily with spacing at least $B+1$. Each selection removes at most $B+1$ unsafe positions. At every selected position choose a Bob edge of positive reduced cost. The intervening gaps give legal connectors between all selected edges. Extend the resulting Bob path at its two free ends. Its reduced cost is at least $\gamma_+$ times the number of selected positions. The right inequality holds along every actual Bob path. The potential telescope varies by at most its oscillation. For a prescribed Bob start the same proof discards the first $B$ positions before choosing the witnesses, changing the bound by a constant. If all reduced costs vanish, the telescope alone gives the result.

Thus for any invariant Alice law $\eta$, the asymptotic expected payoff is $b_*$ exactly when $\eta$ is supported on $X_+$. The original game attains its upper joint threshold $b_*$ exactly when the safe subgraph contains a directed cycle. A safe cycle gives an actual periodic Alice strategy. If there is no safe cycle, every block of $|V_H|$ Alice edges contains an unsafe edge, so

$$
V \le b_*-\frac{\gamma_+}{(B+1)|V_H|}.
$$

Exact cycle-mean arithmetic in $K$ and a directed cycle search therefore decide the closed threshold $V\ge b_*$ and give an explicit separation margin in the strict case. When equality holds, the maximal entropy of the positive-temperature ground face is the logarithm of the Perron spectral radius of the safe edge graph. This calculation uses the same recovered physical edges as the threshold test. The two cycle means bound the original value.

The two endpoint criteria should be read with the original scope of Q6.1. For unrestricted instances the first volume's Theorem 22.1 gives undecidability of zero comparison even under the promise that the value belongs to $K$. The present lower and upper thresholds are derived from the input's synchronized product. The general field-membership question remains open.

### 194.7. Physical examples, overlap and the remaining original question

For a concrete strict branch, take one-vertex Alice with distinct loops $A,B$ and complete two-vertex Bob, including loops. Add $\sqrt2$ to every entry of the literal matrices

$$
M_A=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad
M_B=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
$$

The joint floor is $a_*=\sqrt2$. The zero-$A$ edges switch Bob states and the sole zero-$B$ edge loops at state $0$. Its projected $Y_0$ is the even shift, in which successive $B$ symbols have an even number of intervening $A$ symbols. Its right-resolving adjacency is $\begin{pmatrix}1&1\\1&0\end{pmatrix}$, so (194.15) equals $\log((1+\sqrt5)/2)$. Every word of length at most two has a zero lift, while $BAB$ does not. Repeating $BAB$ forces at least one unit of residual cost per period, and Bob's constant state-$0$ response matches that bound. Thus $r(BAB)=\sqrt2+1/3$, whereas $r(B)=\sqrt2$. This verifies a nontrivial sofic lower ground face and strict pressure using actual whole-word responses.

For an affine branch on the same two primitive graphs, add $\sqrt2$ to every entry of

$$
M_A=\begin{pmatrix}0&0\\1&1\end{pmatrix},\qquad
M_B=\begin{pmatrix}1&1\\0&0\end{pmatrix}.
$$

Bob can use the current letter to choose its source state and the next letter to choose its destination state, since he sees the whole word. Every word has a zero lift. Hence $F(w)=\sqrt2|w|$, $V=\sqrt2$, and $\mathcal P(\beta)=\beta\sqrt2+\log2$. Every $\mu_\beta$ is fair Bernoulli. A prescribed Bob start adds at most one residual unit. The offline information structure is essential to this example.

The specialized antecedents are [Continuation I, §§67–97](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#67-zero-temperature-pressure-of-the-same-nonuniform-game). In particular §§67–70 already prove bounded-defect pressure, ground-support and language results for their fixed nonuniform game. §§71–78 prove its renewal pressure, stationary equilibrium, strict convexity, testing and zero-temperature selection. §§79 and 81–96 extend particular physical witnesses and sharpen finite-word testing, score resolution and binning. Section 97 treats exact finite physical search and cycle drift for specified two-state families. The present append supplies the general primitive-pair construction, the terminating test at the joint minimum-cycle floor, its exact sofic minimizing ground face, and the exponent for actual invariant cylinder observations. It does not replace those specialized formulas or their sharper asymptotics. Section 193 concerns its explicitly perturbed rotation pair, while the hypotheses of §§194.1–194.5 allow arbitrary primitive pairs.

The original offline definition and Question 6.1 are literature-attested in Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1). Almost-additive thermodynamic formalism is broader prior theory, as cited after Theorem 194.2. The applications and proofs in this append are `repo-derived`. They synthesize the supplied `proof.txt`, `gibbs-proof.txt`, `rigidity.txt`, and `oracle-review.txt`, with the two displayed examples from the supplied `examples.txt`. The supplied review audits the thermodynamic argument and warns that finite approximation alone does not decide equality. The separate zero-reduced-cost argument above supplies precisely the floor decision. No broad literature-priority claim is made.

Question 6.1 asks for finite-time exact value output for arbitrary primitive $K$ inputs and asks whether their values always lie in $K$. The endpoint algorithms output an exact field value when $V$ equals one of the two synchronized product cycle bounds. In the interior they give strict field gaps and effective pressure approximation. The general field-membership question remains open. This minimizing sofic ground shift also does not identify the non-improvable-strategy shift in the paper's equation (19) or settle Question 6.2. [Original questions](https://arxiv.org/html/2603.21449v1#S6)

## 追加锚（本行以下为增补区）
