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


## 195. Singular closed equality on a reachable rank-two grid and finite face-circulation certificates

This section continues §194 at Theory pin `fa74617c5bfbc5cdd157c5f1bc29b0acd8067f1b`. All payoffs lie in $K=\mathbb Q(\sqrt2)$ with its positive embedding. Alice commits to one whole legal physical word; Bob, knowing that word, chooses one whole legal responding walk. Terminal vertices remain free. We prescribe Alice start $A$ and Bob start $0$ below, and prove that prescribing other starts does not change the value. The result concerns the original primitive physical game, with no replacement by an uncompiled continuous-state source.

The new conclusion is a complete classification of stationary zero-loss score occupations for a concrete game with genuinely reachable, independent two-index rows. Every such occupation is a mixture of two nonatomic one-dimensional boundary laws. Thus equality certificates requiring density with respect to two-dimensional phase volume, or requiring finite atomic circulation, both miss the **same true closed cap** $V=0$. A finite certificate allowing lower-dimensional closed faces succeeds. This is an obstruction to those certificate schemes, not a new unrestricted Q6.1 decision or undecidability theorem.

### 195.1. The complete physical game, closed guards and prescribed starts

Put $\theta=\sqrt2-1$ and $q=1-\theta$. For $\delta\in\{\theta,\theta-1\}$ define

$$
a_\delta=\max(0,-\delta),\qquad b_\delta=\min(1,1-\delta),\qquad
 d_X(\delta)=\tfrac13(-\delta,2\delta,-\delta),
$$

$$
C_X^h(\delta)=
\begin{pmatrix}0&b_\delta&1\\-a_\delta&0&1\\0&h&0\end{pmatrix},
\qquad M_X^h(\delta)(i,j)=C_X^h(\delta)(i,j)+d_X(\delta)_j,
\quad h\in\{0,1\}.
\tag{195.1}
$$

Obtain $M_Y^h(\delta)$ by interchanging indices $1,2$ in both rows and columns of $M_X^h(\delta)$. Also put

$$
M_R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},
\qquad M_L(i,j)=-1.
\tag{195.2}
$$

Alice has exactly the following eleven physical edges on vertices $A,B$; subtracting $1$ from a matrix means subtracting it from **every** entry.

| Physical edges | Source and target | Bob cost matrix |
|---|---|---|
| $X_\delta,Y_\delta$, each $\delta\in\{\theta,\theta-1\}$ | $A\to B$ | $M_X^0(\delta),M_Y^0(\delta)$ |
| $R$ | $B\to A$ | $M_R$ |
| $L$ | $A\to A$ | $M_L$ |
| $U_{X,\delta},U_{Y,\delta}$, each $\delta\in\{\theta,\theta-1\}$ | $A\to A$ | $M_X^1(\delta)-1,M_Y^1(\delta)-1$ |
| $U_I$ | $A\to A$ | $M_R-1$ |

Bob has vertices $0,1,2$ and exactly one physical edge for every ordered pair, including loops. Each matrix specifies all nine corresponding payoffs. Thus all $99$ payoffs are finite elements of $\tfrac13\mathbb Z[\sqrt2]$, all physical durations are one, and no Bob transition is deleted. Alice's Boolean support is still exactly $A\to A,A\to B,B\to A$; the preparation adds parallel loops only. Its multiplicity adjacency and square are

$$
\begin{pmatrix}6&4\\1&0\end{pmatrix},\qquad
\begin{pmatrix}40&24\\6&4\end{pmatrix}>0.
$$

Bob's adjacency is the all-one $3\times3$ matrix. Both original physical supports are therefore primitive.

With the prescribed starts, let

$$
S(\varepsilon)=(0,+\infty,+\infty),\qquad
S(we)_j=\min_i\{S(w)_i+M_e(i,j)\},\qquad W(w)=\min_jS(w)_j.
\tag{195.3}
$$

Splitting a legal Bob walk at its last edge proves inductively that $S(w)_j$ is the minimum over whole Bob walks from $0$ ending at $j$. This keeps the offline order and the free final minimum. There is no Bob restart at returns, preparation boundaries or certificate boundaries. Every row is finite after its first physical edge.

For finite rows write

$$
\mu(S)=\tfrac13(S_0+S_1+S_2),\qquad x=S_1-S_0,\quad y=S_2-S_0,
\qquad c(x,y)=\tfrac13(-(x+y),2x-y,2y-x).
$$

The diagonal sums of every critical move and $R$ are zero. Comparing each true column minimum to its diagonal candidate gives $\mu(F_eS)\le\mu(S)$ on **all** finite rows. The preparation letters and $L$ have diagonal sum $-3$, and hence $\mu(F_eS)\le\mu(S)-1$. Equality for $X_\delta$ holds exactly on the closed guard

$$
0\le x,y\le1,\qquad 0\le x+\delta\le1,\qquad x\le y,
\tag{195.4}
$$

and there its actual update is $(x,y)\mapsto(x+\delta,y)$. For $Y_\delta$ exchange $x,y$. For $R$ the equality guard is $[0,1]^2$ and the update is the identity. To see these are exact guards, subtract the column shifts in (195.1) and compare all off-diagonal candidates against the diagonal ones: they give $x\le b_\delta$, $x\ge a_\delta$, $0\le y\le1$, $x-y\le h$, and $y-x\le1$. For $h=0$ these are precisely (195.4). For $h=1$ on the square the coupling imposes no further restriction. This also verifies every endpoint and wrap tie. Preparations have that same diagonal rule with the additional scalar loss one.

The supplied assignment cap is $\Lambda=0$, with vertex potential zero. Each critical guard is nonempty, so its diagonal assignment is minimizing and has weight zero. The preparation letters and $L$ have assignment weight $-1$: for $L$ every permutation has that weight, and for each preparation its shifted diagonal is attained on its nonempty guard. A critical move followed by $R$ gives an Alice cycle of assignment mean zero. Thus the maximum assignment-cycle mean is exactly zero.

### 195.2. Actual rank-two rows and the exact all-horizon value

The physical first letter $L$ sends the prescribed-start row to $(-1,-1,-1)$. Given $k\ge0$ and independently $0\le a,b\le k$, follow it by $a$ balanced $U_X$ rotations, $k-a$ copies of $U_I$, then $b$ balanced $U_Y$ rotations and $k-b$ copies of $U_I$. At a coordinate phase below $q$ use $\delta=\theta$; otherwise use $\delta=\theta-1$. These choices are predetermined by $a,b$. Every phase lies in $[0,1)$, so each designated diagonal is an actual minimum. At the common physical time $1+2k$ the exact row is

$$
S(w_{kab})=(-1-2k)\mathbf1+c(x_a,x_b),\qquad x_j=\{j\theta\}.
\tag{195.5}
$$

There are exactly $(k+1)^2$ different rows in this family at that time: the coefficient of $\sqrt2$ in $x_j$ is $j$. The normalized union is dense in $[0,1]^2$ by independent irrational rotations. In particular the actual length-five word

$$
L\,U_{X,\theta}\,U_I\,U_{Y,\theta}\,U_{Y,\theta}
$$

has phases $(\theta,2\theta)$, row $(-5-\theta,-5,-5+\theta)$ and payoff $-5-\theta$. The negative preparation scalar in (195.5) is retained; normalization does not erase its physical cost. The grid mechanism is inherited from continuation I §66. Its coexistence with entirely singular invariant equality occupations is the additional point here.

Every physical entry has absolute value at most $4$. The first finite row has $\mu\le4$, and every later mean increment is nonpositive. Hence $W(w)\le4$ for every nonempty legal word. For a matching lower rate, take $L$, then at each visit to $A$ advance a smaller coordinate by $\theta$ modulo one with its critical $X$ or $Y$ letter, followed by $R$. Break ties by choosing $X$. This determines one infinite physical Alice word. The guards hold, the mean remains $-1$, and the phases stay in $[0,1)^2$. Since $\min c(x,y)\in[-2/3,0]$, at every positive physical horizon

$$
W(w_{[1,n]})\ge-5/3.
$$

Consequently, for $H_n=\max\{W(w):w\text{ starts at }A,\ |w|=n\}$,

$$
-5/3\le H_n\le4\quad(n\ge1),\qquad V=\lim_n H_n/n=0.
\tag{195.6}
$$

Thus $V\ge\tau$ iff $\tau\le0$ for every $\tau\in K$, **including equality**. Adding $\tau$ to all $99$ payoffs shifts the value and supplied cap to $\tau$. The same smaller-coordinate continuation after any fixed prefix (195.5) keeps its actual mean $-1-2k$ and bounded terminal correction, so that row also has continuation rate zero without a Bob restart. Any prescribed Bob vertex is reset by the same actual $L$; an Alice start at $B$ permits one $R$ before $L$. These bounded prefixes, together with the uniform upper bound, give the same value for all prescribed starts and for the free-start game.

### 195.3. Forced boundary and the uniform $36/\eta$ physical hitting bound

A stationary tight occupation is a probability measure $\nu$ on pairs $(e,z)$, with $e$ an actual physical edge and $z$ in its closed zero-loss guard, whose source mode/phase marginal equals its target mode/updated-phase marginal. This is an occupation of conditional endpoint **score rows**, not an online Bob policy. Preparations and $L$ have loss at least one and cannot occur. Mode balance gives mass $1/2$ to $A\to B$ moves and $1/2$ to $R$. Since $R$ is the identity, the normalized law $\rho$ at $A$ is stationary for the move relation (195.4).

Put $M(x,y)=\max(x,y)$. An allowed move advances a smaller coordinate and leaves the other fixed, so $M$ never decreases, including on wrap branches. If an infinite tight move path had $M\le m<1$, a coordinate moved infinitely often would follow its initial phase plus $j\theta$ modulo one on its own successive moves. Irrational density contradicts that bound. More precisely:

**Lemma 195.1 (Uniform hitting).** For $0<\eta\le1$, every infinite tight path sampled from $A$ satisfies $M>1-\eta$ within $36/\eta$ physical edges, uniformly in the starting phase and controller choices. Starting at $B$ costs at most one additional physical $R$.

*Proof.* Choose the first continued-fraction denominator $Q$ of $\theta$ with $Q>3/\eta$. Its recurrence $Q_{\rm next}=2Q+Q_{\rm prev}$ gives $Q\le9/\eta$. For the convergent $p/Q$, the points with indices $j=0,\ldots,Q-1$ differ from their partners on the translated rational $Q$-grid by less than $1/Q$. The partners are distinct, so the covering radius is at most $3/(2Q)<\eta/2$. These $Q$ points therefore hit the open arc $(1-\eta,1)$ from every initial phase. In $2Q$ moves one coordinate has moved at least $Q$ times, so its initial and successive visited phases include that block. Including the returns uses at most $4Q\le36/\eta$ physical edges. If $M=1$ the conclusion already holds; as long as $M<1$, all representatives are the usual half-open ones. The target arc is open and avoids the seam. Thus neither choosing a closed wrap endpoint nor representing $0$ by $1$ creates an exception. $\square$

**Theorem 195.2 (Boundary support).** Every stationary tight occupation has phase support in

$$
E=\{(x,1):0\le x\le1\}\ \cup\ \{(1,y):0\le y\le1\}.
\tag{195.7}
$$

*Proof.* Stationarity gives $\int(M(T_ez)-M(z))\,d\nu=0$. On each closed guard the integrand is continuous and nonnegative, so it vanishes on that edge measure's support. The common source/target marginal support is compact. With finitely many continuous maps on compact domains, each of its points has an outgoing support edge, and every support edge lands in the same marginal support. Repeating gives an infinite tight path along which $M$ is constant. A starting value below $1$ contradicts Lemma 195.1. Hence the entire support has $M=1$. $\square$

This is the elementary measure-to-path support principle of the base volume §27, with a new forced-boundary calculation for this physical coupled relation.

### 195.4. Complete classification, seam atoms and anti-wrap

**Theorem 195.3 (All stationary zero-loss occupations).** There are exactly two extremal stationary tight occupations $\nu_X,\nu_Y$. Every stationary tight occupation is

$$
\nu=\alpha\nu_X+(1-\alpha)\nu_Y,\qquad 0\le\alpha\le1.
\tag{195.8}
$$

For $\nu_X$, the $A$-phase is uniform on $(x,1)$, $X$ rotates its first coordinate by $\theta$ modulo one, and $R$ returns it. For $\nu_Y$ exchange the coordinates and use $Y$. Each mode has mass $1/2$. Both laws are nonatomic and singular with respect to two-dimensional phase volume.

*Proof.* At $(1,1)$ the only permitted moves use $\delta=\theta-1$: $X$ goes to $(\theta,1)$, and $Y$ to $(1,\theta)$. From either image the face axis is forced until any possible corner encounter. Its successive moving coordinates are $\{j\theta\}$ for $j\ge1$. They are distinct, never equal to $1$, and never equal to $q$, since the latter would make $(j+1)\theta$ an integer. Thus a positive corner atom splits between two axes, and any positive part forces at least that mass at infinitely many distinct successors by stationarity. A probability cannot do this, so the corner has zero mass.

Consider any other atom on the top or right face. Away from the corner its axis is forced. At the cut $q$, both literal closed branches are permitted: the $+\theta$ branch lands at coordinate $1$, hence at the null corner; it must carry zero mass. All atomic flow at that cut would therefore take the $\theta-1$ branch to coordinate $0$. Everywhere else the forward image is unique. If the resulting sequence reaches the corner it contradicts zero corner mass. If it avoids the corner it contains infinitely many distinct points: repetition after $k>0$ moves would imply $k\theta\in\mathbb Z$, since each increment is $\theta$ minus an integer. Stationarity would again give infinitely many atoms of at least the original mass. This proves nonatomicity, explicitly including $(0,1),(1,0)$ and both face wrap cuts. In particular the two closed seam representatives cannot be used to manufacture a finite atomic circulation.

The faces exchange no mass except at the now null corner. On the top, push its marginal to $\mathbb R/\mathbb Z$. Both wrap branches give rotation by $\theta$ there, so it is invariant under that rotation. For every nonzero integer $k$, invariance multiplies its $k$th Fourier coefficient by $e^{2\pi i k\theta}\ne1$; the coefficient must vanish. Trigonometric polynomials are uniformly dense in continuous circle functions, for example by Fejér convolution. These coefficients therefore identify the measure as its mass times Lebesgue measure. Nonatomicity makes the lift back to the closed interval unambiguous. The same argument applies to the right face. Mode balance fixes their $R$ copies. This proves (195.8); direct interval translation verifies existence of both extremal laws. $\square$

For an actual tight path after $L$ or any grid prefix (195.5), both coordinates remain below $1$, so it never literally reaches $E$. Its empirical occupations have subsequential limits by compactness of the **original closed** relation, and every limit is classified by Theorem 195.3. Dense rank-two finite rows therefore do not force any positive phase volume for a stationary equality witness.

**Corollary 195.4 (All near-optimal physical experiments).** If actual words $w_n$ from the prescribed starts have lengths tending to infinity and $W(w_n)/|w_n|\to0$, every subsequential empirical edge/input-phase limit, after omitting the one infinite initial row, has form (195.8). Preparations and $L$ have vanishing frequency, $R$ has frequency $1/2$, and all but $o(|w_n|)$ input phases lie in any prescribed positive-radius neighborhood of $E$.

*Proof.* From the entry bound $4$, comparing two column minima bounds output spread by $8$ independently of the input. Thus all finite rows after the first edge lie in the compact invariant body

$$
D=\{(x,y):\max(0,x,y)-\min(0,x,y)\le8\}.
$$

The true mean loss $\ell_e(z)=\mu(z)-\mu(F_ez)$ is continuous, nonnegative, and at least one on preparations and $L$. The first finite mean is uniformly bounded; terminal mean differs from $W$ by at most $8$. Telescoping gives $\sum\ell_e=o(|w_n|)$. Empirical limits exist on the finite union of edge copies of $D$. For every continuous mode/phase test function, the target-minus-source sum telescopes to two bounded endpoint terms. Thus every limit is stationary and has integral loss zero, hence is supported on the actual closed zero-loss relation. Theorem 195.3 applies. The frequencies follow, and compact sets at positive distance from $E$ have limiting measure zero. The latter assertion concerns normalized phases, not their accumulated scalar costs; $\alpha$ may vary with the subsequence. $\square$

### 195.5. A sufficient finite face-circulation certificate and exact verifier

**Theorem 195.5 (Finite certificates at a supplied closed assignment cap).** Consider a finite primitive physical game with complete Bob, a supplied assignment-cap potential certificate over $K$, and a supplied compact invariant $K$-polyhedral score-spread body. On every potential-tight physical edge, choose a minimizing assignment and its closed guard, carrying its actual affine permutation/translation map $T_e$. Supply finitely many nonempty closed $K$-polytopes $P_r$, positive constants $h_r\in K$, affine $K$-charts of their affine hulls, and tight physical edges $e_r$, such that:

1. $P_r$ is contained in the closed guard of $e_r$.
2. Both $P_r$ and $T_{e_r}(P_r)$ lie in the compact score body.
3. At each actual Alice mode, the sum of source measures $h_r\operatorname{vol}_{P_r}|_{P_r}$ equals the sum of target pushforwards $T_{e_r,*}(h_r\operatorname{vol}_{P_r}|_{P_r})$.

Here coordinate volume uses the supplied chart, dimensions may differ, dimension zero means point mass, and the total mass must be finite and nonzero. Then the physical value equals the supplied cap, from each specified pair of physical starts and with free ends. All conditions on the supplied certificate have a finite exact verifier in $K$ arithmetic.

*Proof of sufficiency.* The supplied assignment potential means that the per-edge assignment upper increment is at most the cap plus the target-minus-source vertex potential; on potential-tight edges it is exactly this increment. On the closed minimizing-assignment guard every designated column candidate is a true minimum. Thus the sum of the updated scores equals the old sum plus the chosen assignment sum, and normalization gives the stated affine permutation/translation $T_e$.

The three conditions give a nonzero finite stationary tight occupation. Normalize it. The compact-support argument in Theorem 195.2 supplies an infinite tight **physical** word from a finite reference row. The assignment telescope makes its mean equal to length times cap plus bounded potential correction. Bounded spread changes mean to terminal minimum by a bounded amount.

Connect the prescribed Alice vertex to the reference mode by an actual finite physical connector of positive length. The primitive Alice support permits such a connector, and complete Bob makes the prescribed-start row finite. Let $A_0$ be that actual finite endpoint row and $C_0$ the finite reference row at the same mode. For every same physical suffix $w$, monotonicity and additive equivariance imply

$$
\|F_w(A_0)-F_w(C_0)\|_\infty\le\|A_0-C_0\|_\infty.
\tag{195.9}
$$

The minimum terminal coordinate obeys the same bound. The connector followed by prefixes of the tight word therefore has payoff length times cap plus $O(1)$ at every sufficiently large horizon. The assignment potential gives the matching upper bound. Bob still follows one whole path from its one prescribed initial vertex; the reference row is not identified with an actually reached phase. $\square$

*Exact verifier.* Check the supplied cap/potential and assignments by finite assignment comparison and field inequalities. Verify affine maps, guard and body containments by exact linear algebra and linear feasibility over $K$; the supplied body's invariance is likewise checked on the finitely many affine minimizing-candidate pieces of each physical update. For circulation, group the source and image measures by dimension and by coincident affine hull. Transform each group to a common affine $K$-chart; coordinate change multiplies density by an absolute determinant or its reciprocal in $K$. Subdivide by all finitely many supporting hyperplanes and compare total constant densities on each nonempty relatively open full-dimensional arrangement cell of that hull. Boundaries of such cells have zero volume in that dimension. Distinct same-dimensional affine hulls intersect in lower-dimensional null sets. Contributions of different dimensions are mutually singular after removing their finitely many lower-dimensional supports, so they are checked separately; zero-dimensional masses are checked point by point. Triangulating polytopes into simplices computes their chart volumes in $K$, and checks finite nonzero total mass exactly. This is a terminating verifier, with no equality tolerance or typical-real-point construction.

Closed containment is essential: it gives compact support and actual legal outgoing edges at seams and singleton contacts. Almost-everywhere containment in open guards would not establish that step. For sparse primitive Bob, the same sufficient construction is available after a supplied physical blocking length making every endpoint matrix finite, retaining each block's true physical duration. This example needs no blocking.

For $\nu_X$ the entire certificate has three entries, each with density $1/2$ in coordinate $x$ on the top face:

| Input mode | Physical edge | Input face | Target face |
|---|---|---|---|
| $A$ | $X_\theta$ | $(x,1),\ x\in[0,q]$ | $(x,1),\ x\in[\theta,1]$ |
| $A$ | $X_{\theta-1}$ | $(x,1),\ x\in[q,1]$ | $(x,1),\ x\in[0,\theta]$ |
| $B$ | $R$ | $(x,1),\ x\in[0,1]$ | $(x,1),\ x\in[0,1]$ |

At $A$ the two outgoing intervals cover $[0,1]$ once almost everywhere and match the incoming $R$ interval. At $B$ their two translated images do the same. Total mass is $((q+\theta)+1)/2=1$. All six intervals are closed, and both physical choices at $x=q$ satisfy their true guards. Those contacts are preserved despite zero length. Swapping $x,y$ gives $\nu_Y$. This finite exact equality witness requires no executable periodic cycle.

### 195.6. The precise certificate obstruction and remaining scope

Consider a positive equality branch which enumerates phase polytopes with nonnegative densities relative to two-dimensional phase area, and accepts only after verifying a nonzero stationary zero-loss circulation at the supplied cap. It fails on (195.1)–(195.2): Theorem 195.2 puts every such measure on the area-zero set $E$. Every area-absolutely-continuous stationary tight measure is therefore zero, although the original game's exact value is its cap $0$. This remains true for arbitrary integrable densities and countably many cells, not only constant or polynomial density ansatzes.

Replacing the densities by finite atomic circulation also fails, by Theorem 195.3. Equivalently, a nonzero finite atomic flow contains a positive directed cycle. A nonempty tight physical cycle must contain a move, and at least one coordinate moves $k>0$ times. Returning to its same literal coordinate would require $k\theta\in\mathbb Z$. This is impossible even with all closed seam contacts: every increment is $\theta$ minus an integer. Thus neither wrapping nor switching axes at the corner restores a finite cycle. A one-dimensional face certificate nevertheless proves this **same closed equality**, and shifting all entries gives the same statement at any supplied $K$ cap.

Enumerating all finite face-circulation certificates with $K$ data is an effective positive semidecision for the sufficient class of Theorem 195.5. It can be dovetailed with exact finite-horizon positive-loss searches for strict subcap values. No completeness theorem for this certificate class is proved: stationary singular measures on nonpolyhedral supports are not excluded for other inputs. This section supplies neither a general finite-time exact-value algorithm for Q6.1 nor a new field-membership assertion nor a general undecidability reduction. In particular it does not reopen or replace the unrestricted zero-comparison obstruction recalled in §194.6; its new obstruction is specifically to the two certificate schemes above. The general field-membership question remains open.

### 195.7. Exact replay evidence, source overlap and attribution

The local standard-library replay `replay.py` uses only exact integer pairs $a+b\sqrt2$, with scores and matrices multiplied by three. Signs are decided by integer signs and square comparison. The supplied `replay-output.json` and owner `owner-replay.json` are byte-identical and report `all_checks_passed: true`. The recorded invocation is `python3 -B replay.py > replay-output.json`, with exit code zero. These finite checks corroborate the displayed construction; they do not replace the infinite-path, compactness, classification or verifier proofs.

| Exact check | Recorded result |
|---|---|
| Whole legal Alice words of lengths $0$–$3$ | $499$, each tested with free Bob start and each of the three prescribed Bob starts |
| Endpoint recurrence versus whole Bob paths | $1,996$ endpoint-row comparisons against $72,330$ whole legal Bob vertex sequences |
| Actual independent-index rows, $k=0,\ldots,12$ | $819$ rows; $(k+1)^2$ at physical time $1+2k$, including $169$ at time $25$ |
| Literal critical closed guards and equality | $1,444$ checks, including endpoints, both wrap cuts and irrational phases |
| Three-entry certificate | Exact interval translations and density balance, mass $1$, and closed endpoint guard checks |
| Actual optimal prefix | $8,193$ physical edges; mean $-1$ after $L$ and payoff at least $-5/3$ at every checked prefix |

The length-five sample has exact triple-scaled row $(-12-3\sqrt2,-15,-18+3\sqrt2)$. After the $8,193$-edge prefix the exact triple-scaled terminal row is

$$
(5788-4096\sqrt2,\ -4298+3038\sqrt2,\ -1499+1058\sqrt2),
$$

and its maximum phase is $-3362+2378\sqrt2<1$. The exact covering table below records the first convergent denominator $Q>3/\eta$, physical bound $4Q\le36/\eta$, and largest circular gap of the first $Q$ rotation points. Every displayed gap is strictly below its row's $\eta$, so its arbitrary translated point set hits the open top arc.

| $\eta$ | $Q$ | Physical bound $4Q$ | Exact largest circular gap |
|---|---:|---:|---|
| $1/2$ | $12$ | $48$ | $10-7\sqrt2$ |
| $1/4$ | $29$ | $116$ | $-24+17\sqrt2$ |
| $1/8$ | $29$ | $116$ | $-24+17\sqrt2$ |
| $1/16$ | $70$ | $280$ | $58-41\sqrt2$ |
| $1/32$ | $169$ | $676$ | $-140+99\sqrt2$ |
| $1/64$ | $408$ | $1,632$ | $338-239\sqrt2$ |
| $1/128$ | $408$ | $1,632$ | $338-239\sqrt2$ |
| $1/256$ | $985$ | $3,940$ | $-816+577\sqrt2$ |
| $1/512$ | $2,378$ | $9,512$ | $1970-1393\sqrt2$ |
| $1/1024$ | $5,741$ | $22,964$ | $-4756+3363\sqrt2$ |

**Source overlap.** The physical coupled matrices and smaller-coordinate schedule come from the [base volume, §§2–4](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md); its §27 already supplies the stationary-support principle. The [first continuation, §66](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md) supplies the actual same-time independent-index grid mechanism. The [second continuation, §§152–157](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_II.md) already treats closed endpoints, observer complexity and exact positive-loss bounds. The [third continuation, §§181–183 and §§188–193](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_III.md) distinguishes virtual viability from physical rows, sparse support, injective words, finite executable cycles, aperiodic optima and exact period gaps. Section 194 of this volume already gives arbitrary-primitive physical splicing, product-floor/ceiling equality tests and exact periodic enclosures. These antecedents are not claimed anew.

The predecessor checkpoint is `../../q61-cartesian-wu-petz-20261210/q61/proof.txt`. The supplied proof records reads of the six Theory sources, including `MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md`, and exact byte agreement at the present Theory pin with its earlier `97bd0770435d32a2fafa72a84ced8481cf59fb66` basis. It also records inspection of `MeyerovitchYoungQ61Complete.lean` and `MeyerovitchYoungQ61AssignmentGuards.lean` at observed main-checkout HEAD `ed6f4108e7507c3fe99788791ebb7cca289da1fb`, and statement-list inspection of `Q61Subcritical`, `Q61CycleValue`, `Q61FrequencyGap` and `Q61DFAIntersection`. The complete-matrix reduction, endpoint recurrence, closed assignment guards and telescoping losses already occur there. No Lean/kernel verification or independent review is claimed.

The original offline game and questions are literature-attested in Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §6](https://arxiv.org/html/2603.21449v1#S6). The owner reported a live metadata/original-HTML verification on 10 December 2026; this append does not claim a further live source check. The present classification, uniform hitting bound, same-support reachable preparation and sufficient face-circulation verifier are `repo-derived` from the supplied `proof.txt` and exact replay. No exhaustive literature-priority claim is made.

For provenance, the supplied proof records SHA-256 hashes of the predecessor and source files:

| Source | SHA-256 |
|---|---|
| Predecessor `proof.txt` | `b47853b05c343cab30c1a9c1154fc1e773380ec81a07070e4bf2d0446cc6f4c5` |
| Assignment/coupled-rotation base volume | `70ea8b7ef25bdcb8397f6a369b430d0ef380583718a09582b3857ba3666f91e9` |
| Continuation I | `f27e32e87cf2c888582bd8ada6e57d3ea35e0aa685a23069baa1eb961302563c` |
| Continuation II | `b10e68f14498a4ddab66d30f4047e7fb6a6e753b189230898dd5de890f29f215` |
| Continuation III | `70437ac4e5a2fc19b43e9c09c58900d248a3a5b734370776d6f3b52df7fff419` |
| Continuation IV before this append | `b4f6be3b7693ed08472f26a3929a4ec4aabcdf848e35406f78e9f1366fd31fd3` |
| `MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md` | `17ce792eb4b22e141cab06e9e1edeb20287b9c06dbcb1d1a8bec11890a97ca8a` |
| `MeyerovitchYoungQ61Complete.lean` | `93e9f5bfcf8a0870089e8765c616a1c1cc1887251c1f099b9a8795e78b5f9fde` |
| `MeyerovitchYoungQ61AssignmentGuards.lean` | `64c51a4aed62d8c8eba7f6caf8639b0313929a53f823052c3b2d74fdd374c6a1` |

The exact value output here is $V=0$ for the displayed original primitive game, also after prescribed starts and at its closed assignment cap. The deliverable is a sufficient finite certificate and a proved failure of volume-density and finite-atomic equality certificates. Completeness of finite face certificates for arbitrary inputs, exact unrestricted Q6.1 output and general field membership are not established by this section.

## 追加锚（本行以下为增补区）

## 196. Exact recurrent-slack attraction, physical occupation selection and a fixed-suffix boundary

This append follows §195 at Theory source pin `4c87724bcbb9f6807104ba8dfe3ca3d8bd1f9f55`. The paper first lets Alice fix her whole physical word and then lets Bob minimize over whole legal responding walks with free endpoints. Here we retain the same offline order and prescribe both initial vertices, keeping Bob's terminal vertex free. The new conclusions concern the exact occupation selected by a **specified suffix** and the realizability of the occupations in Theorem 195.3. They do not decide unrestricted Question 6.1. The original question and conventions are those of Meyerovitch and Young, [arXiv:2603.21449v1, §§4 and 6](https://arxiv.org/html/2603.21449v1#S6).

For the limiting game value, prescribed initial vertices give the same value as free initial vertices on primitive graphs. An Alice prefix of fixed length can reach any chosen Alice start with a uniformly bounded payoff contribution. Every Bob continuation starts at some legal vertex, so its cost is bounded below by the free-start minimum on the suffix. In the other direction, a fixed primitive length for Bob lets him reach whichever start minimizes the remaining suffix, uniformly bounding the contribution of the initial segment. These comparisons use only bounded edge payoffs and apply after division by the physical horizon. The occupation conclusions below keep the prescribed actual prefix.

### 196.1. Exact limiting offsets and zero-contact reachability

Let Bob have $d$ states with complete physical support, including loops, and finite matrices $M_e$. A nonempty legal physical prefix from the prescribed Bob vertex produces a finite actual row $A(0)$. Fix a legal infinite Alice suffix $e_0,e_1,\ldots$ starting at the prefix's terminal Alice mode. As in (195.3),

$$
F_e(S)_j=\min_i\{S_i+M_e(i,j)\},\qquad W(S)=\min_jS_j.
$$

Induction on the word length identifies this recurrence with the minimum over whole Bob walks ending at each vertex; no minimizing Bob walk is fixed in advance. Take a finite reference trajectory $C(n+1)=F_{e_n}(C(n))$ for which the designated diagonal is always minimizing. Define its literal column slacks by

$$
a_{ij}(n)=C_i(n)+M_{e_n}(i,j)-C_j(n+1)\ge0,
\qquad a_{jj}(n)=0.
\tag{196.1}
$$

Assume a supplied finite matrix $\Delta\ge0$, with zero diagonal, satisfies

$$
a_{ij}(n)\ge\Delta_{ij}\quad\hbox{for every }n,
\qquad \liminf_{n\to\infty}a_{ij}(n)=\Delta_{ij}
\quad\hbox{for every }i,j.
\tag{196.2}
$$

The second condition requires each infimum to recur arbitrarily late. The entries need not approach their infima simultaneously.

**Theorem 196.1 (Exact recurrent-slack limit).** Put $d_j=A_j(0)-C_j(0)$, $m=\min_jd_j$, and let $\operatorname{dist}_\Delta(i,j)$ be the shortest directed path weight for $\Delta$, including the empty path at $i=j$. Then, along this same physical suffix,

$$
D_j(n):=A_j(n)-C_j(n)\ \downarrow\
h_j:=\min_i\{d_i+\operatorname{dist}_\Delta(i,j)\}.
\tag{196.3}
$$

Consequently the centered actual row approaches the centered reference row translated by $h-\mu(h)\mathbf1$, where $\mu$ is the arithmetic mean. It shadows the reference itself if and only if every vertex is reachable from $\{i:d_i=m\}$ using zero-$\Delta$ arcs. Shadowing from **every finite input row** holds if and only if the zero-arc graph is strongly connected. These are statements about all finite rows, not an assertion that all such rows are physically reachable. If $d$ and $\Delta$ have entries in $K=\mathbb Q(\sqrt2)$, then $h$ is exactly computable in $K$.

*Proof.* Subtraction of the actual reference recurrence gives exactly

$$
D_j(n+1)=\min_i\{D_i(n)+a_{ij}(n)\}.
\tag{196.4}
$$

The zero diagonal makes each coordinate nonincreasing. Nonnegative slacks and a coordinate attaining the minimum show that $\min_jD_j(n)=m$ for all $n$. Thus each coordinate has a finite limit $L_j\le d_j$. For fixed $i,j$, choose $n_k\to\infty$ with $a_{ij}(n_k)\to\Delta_{ij}$. Equation (196.4) gives $L_j\le L_i+\Delta_{ij}$. Iterating along paths gives $L_j\le h_j$.

Conversely $h_j\le d_j$ and $h_j\le h_i+\Delta_{ij}$. If $D(n)\ge h$, every candidate in (196.4) is at least $h_i+\Delta_{ij}\ge h_j$, so induction gives $D(n)\ge h$ and hence $L=h$. Nonnegative weights allow removal of cycles, so shortest paths need at most $d-1$ edges. All $h_j\ge m$, and equality holds precisely when a zero-weight path starts at an initial minimizing coordinate. This proves the first reachability criterion. If the zero graph is not strongly connected, choose $i$ unable to reach some $j$ and take $d_i=0$, all other $d_k=1$. Then $h_i=0<h_j$. Strong connectivity gives the converse. Finite shortest-path arithmetic proves the field claim. $\square$

The same proof applies to **coherent assignments**: choose one coordinate relabelling at each Alice mode so that every selected assignment becomes identity between its source and target labels. Use these labels throughout (196.1)–(196.4), and undo them at each mode in the conclusions. An arbitrary permutation cocycle is not included without a separately verified recurrent lift satisfying these hypotheses.

For sparse Bob the assertion may be applied to supplied genuine physical blocks whose endpoint matrices are all finite and whose selected assignments and recurrent slacks satisfy the same hypotheses. It then gives the limit at block endpoints. Retain all block durations; intermediate occupations must be obtained by the actual physical prefix maps within each block. An endpoint translation must not simply be imposed at every intermediate sparse step. A finite block alphabet gives bounded durations and permits unfolding to physical time. No unconditional sparse one-step extension, or automatic recurrence after a permutation lift, is asserted.

### 196.2. The physically selected translated law and exact total loss

Assume additionally a supplied assignment-cap potential on **every original physical edge**:

$$
\mu(F_eS)-\mu(S)\le\Lambda+U(\operatorname{dst}e)-U(\operatorname{src}e)
\quad\hbox{for every finite }S.
\tag{196.5}
$$

Assume equality along the reference suffix, bounded centered reference rows, and convergence of its empirical physical edge/input-centered-row occupations to a probability $\nu$. Complete Bob bounds the spread of every actual row after one step uniformly, by comparing columns of the finitely many finite matrices.

**Corollary 196.2 (Occupation selection and finite exact repair).** The actual trajectory after the specified literal prefix has occupation limit

$$
\nu_h=(e,z\mapsto(e,z+h-\mu(h)\mathbf1))_*\nu.
\tag{196.6}
$$

For coherent labels use the corresponding translation at each mode. This law equals the supplied $\nu$ if and only if $h$ is scalar, equivalently the reachability criterion in Theorem 196.1 holds. The translated law is always a physically realized stationary zero-loss occupation on the original **closed** tight relation. Its total suffix loss is exactly

$$
\sum_{n\ge0}\left[\Lambda+U(v_{n+1})-U(v_n)
-\bigl(\mu(A(n+1))-\mu(A(n))\bigr)\right]
=\mu(d)-\mu(h).
\tag{196.7}
$$

If the supplied occupation is a finite face-circulation certificate over $K$ and $h\in K^d$, its translated pieces are another finite such certificate, after enlarging an old score body if necessary.

*Proof.* Uniform continuity on the bounded score body and the centered convergence in Theorem 196.1 give (196.6). If a positive-mass mode's bounded conditional law equals its translate, integration of its centered coordinates makes that translation zero. This proves the iff claim, including for coherent relabellings.

Each summand in (196.7) equals $\mu(D(n))-\mu(D(n+1))$ because the reference is potential-tight. Telescoping and (196.3) prove the identity. Telescoping continuous mode/score test functions along the actual trajectory proves stationarity. The loss is continuous and nonnegative; its average tends to zero, so the limiting law is supported on the original closed zero-loss relation. One may also verify the designated guards directly from $h_j\le h_i+\Delta_{ij}\le h_i+a_{ij}(n)$ and then take closure. No open-endpoint replacement is made.

At each mode the source and target certificate coordinates receive the same translation, preserving conservation. Translation preserves the supplied chart densities and $K$-polytope structure. Any pieces outside an old supplied body lie in the closure of actual rows, so a standard complete-matrix spread body contains them and is invariant. This proves the repair assertion. $\square$

Both the reference suffix and its physical realization have $W=n\Lambda+O(1)$ at every sufficiently large physical horizon. The actual prefix's cost and duration remain in the bounded term. The global upper potential and this lower word prove value $\Lambda$. In particular, failure to shadow **one supplied occupation** is not a new negative test for cap equality: the same word realizes its translated replacement at the same cap. Finite total loss does not imply eventual exact tightness.

### 196.3. A finite exact test on supplied recurrent polyhedral atlases

Suppose a supplied coherent tight atlas has finitely many $K$-polyhedral branch pieces, affine reference rows and physical updates over $K$, and a proved orbit dense arbitrarily late within each selected positive-dimensional branch. Irrational rotations with the displayed cyclic physical returns below have this property. A dense reachable set alone does not prove it for a product or skew atlas.

The slacks are affine on every branch. Exact linear optimization over the **closed** pieces computes their global minima $\Delta_{ij}$; branch recurrence verifies (196.2), even when a minimizing seam is never visited exactly. With a supplied $K$ reference start and literal finite $K$ input row, (196.3) and finite zero-arc reachability therefore decide which translated occupation this suffix selects, using finite exact $K$ arithmetic. A singleton branch visited just once must instead be processed as part of the finite prefix; it cannot supply a recurrent minimum. This is an effective test for the stated supplied recurrent subclass, not an existence algorithm for arbitrary atlases or arbitrary Q6.1 inputs.

### 196.4. Exact selection of both boundary laws in the unchanged §195 game

Use exactly the eleven Alice edges, all nine Bob transitions, matrices, starts $(A,0)$ and cap $0$ of (195.1)–(195.4). Put $\theta=\sqrt2-1$ and $q=1-\theta$. After the actual first letter $L$, the row is $A(0)=(-1,-1,-1)$. Start the virtual comparison at $C(0)=c(0,1)$, and use only $X$ moves, each followed by the physical $R$. At phase $t_k=\{k\theta\}$ select $X_\theta$ if $t_k<q$ and $X_{\theta-1}$ otherwise. This fixes one infinite physical word independently of Bob's response.

**Proposition 196.3 (Boundary slack matrix and exact suffix loss).** The recurrent physical-step slack matrix is

$$
\Delta_X=\begin{pmatrix}0&0&0\\0&0&0\\1&0&0\end{pmatrix}.
\tag{196.8}
$$

Here $d=(-2/3,-2/3,-5/3)$, $h=(-5/3)\mathbf1$, and the exact total loss after $L$ is $2/3$. The actual occupation converges to the specific extremal law $\nu_X$ of Theorem 195.3. Swapping coordinates $1,2$ gives $\nu_Y$ and the same total loss.

*Proof.* For input $c(t,1)$, the $X_\delta$ slacks are

$$
\begin{pmatrix}
0&b_\delta-t&0\\
t-a_\delta&0&t\\
1&1-t&0
\end{pmatrix},
$$

on $t\in[0,q]$ for $\delta=\theta$ and $t\in[q,1]$ for $\delta=\theta-1$. The $R$ slacks on $c(t,1)$ are

$$
\begin{pmatrix}0&1-t&0\\t&0&t\\1&2-t&0\end{pmatrix},\qquad t\in[0,1].
$$

Their entrywise closed minima give (196.8). Irrational recurrence verifies (196.2) in physical time, including both move and return phases. The zero graph is strongly connected: $2\to1\to0$ and $0\to2$ suffice. In particular the contact $2\to1$ at the closed endpoint $t=1$ is used even though this orbit never hits $1$. Formula (196.3) gives $h$; (196.7) gives $-1-(-5/3)=2/3$. Irrational equidistribution identifies the reference occupation as $\nu_X$, and Corollary 196.2 transfers it physically. At every suffix horizon $A_j\ge C_j-5/3$, hence $\mu(A)\ge-5/3$ and $W\ge-7/3$. $\square$

### 196.5. Uniform physical rate, including returns

**Lemma 196.4 (Uniform $72/n$ bound).** For the $X/R$ reference word above, from any finite actual input row,

$$
\operatorname{osc}(A(n)-C(n))\le\frac{72}{n}
\qquad\hbox{for every integer }n\ge174,
\tag{196.9}
$$

where $n$ counts physical suffix edges, including every $R$. The centered-row error is at most the same bound. The $Y/R$ word satisfies the same estimate. For the word following $L$, this also bounds the remaining mean loss before its exact total $2/3$.

*Proof.* For $0<\eta\le\theta/2$, choose the first continued-fraction denominator $Q>3/\eta$. As in Lemma 195.1, $Q\le9/\eta$, and every $Q$ consecutive rotation phases hit every open interval of length $\eta$. Indeed the translated rational $Q$-grid approximation has covering radius less than $3/(2Q)<\eta/2$.

Within each $Q$-move block, $0\to1$ has slack below $\eta$ at $t\in(q-\eta,q)$ on $X_\theta$; $1\to0$ does so at $t\in(q,q+\eta)$ on $X_{\theta-1}$; and $2\to1$ does so at $t\in(1-\eta,1)$ on that same minus branch. The arc $0\to2$ has slack zero on every $X$ move. These intervals lie inside their respective branches since $\eta\le\theta/2$. This contact graph is strongly connected.

A coordinate initially at $m=\min D(0)$ stays at $m$. At the start of a block, if a nonempty set of coordinates is already at most $m+r\eta$, an outgoing contact to its complement reaches a new coordinate at most $m+(r+1)\eta$ during that block. Reached values never increase. With three coordinates, two complete blocks suffice to put all values in $[m,m+2\eta]$. They use $4Q\le36/\eta$ physical edges. Set $\eta=36/n$; then $4Q\le n$ and the oscillation is at most $2\eta=72/n$. The restriction on $\eta$ holds for $n\ge174$; exactly, $36/174=6/29<(\sqrt2-1)/2$ follows from $41^2<2\cdot29^2$. Centering cannot increase the sup norm beyond the oscillation. $\square$

### 196.6. Every classified mixture is physically realizable

**Theorem 196.5 (All mixtures from one literal continuing row).** Every law $\alpha\nu_X+(1-\alpha)\nu_Y$, $0\le\alpha\le1$, is the empirical occupation limit of one predetermined actual infinite physical word from $(A,0)$ whose payoff rate is $0$ at all horizons. Thus the physically obtainable stationary tight occupations in this game are exactly the simplex classified in Theorem 195.3.

*Proof.* Begin with the actual $L$. At stage $k$, use the first $\lfloor\alpha k\rfloor$ moves of the $X$ reference rotation from phase zero, each followed by $R$, then the first $k-\lfloor\alpha k\rfloor$ moves of the $Y$ reference rotation from phase zero, each followed by $R$. Omit empty blocks. Only the comparison reference is restarted; all matrices act on the same continuing actual row.

The actual input spread is at most $8$ by §195, and each reference spread is at most $1$. The nonnegative loss on any initial segment of one block is at most $\mu(d)-\min d\le\operatorname{osc}(d)\le9$, by (196.4). Through stage $K$ there are $K(K+1)$ physical suffix edges and loss at most $18K$; a partial next stage adds at most $18$. The actual terminal mean differs from its minimum by at most $8$. Hence $W/n\to0$ at every physical horizon.

For any continuous edge/centered-score test function, Lemma 196.4 allows a fixed initial segment of each block to be discarded, with uniformly small subsequent discrepancy independently of the actual input row. The reference empirical law of a block converges to its uniform face law by irrational equidistribution. Both block lengths tend to infinity for $0<\alpha<1$; at the endpoints only one kind is present. The fraction of $X$ moves is

$$
\frac{\sum_{k\le K}\lfloor\alpha k\rfloor}{\sum_{k\le K}k}\longrightarrow\alpha.
$$

A partial stage has $O(K)$ edges against $O(K^2)$ preceding edges, so it cannot change the full empirical limit. This proves sufficiency. Necessity is the classification and near-optimal-limit result already proved in Theorem 195.3 and Corollary 195.4. $\square$

The assertion is existence for every real $\alpha$. It does not assert an effective encoding of noncomputable $\alpha$, nor a finite $K$-density certificate for a mixture with arbitrary real coefficients. Exact point reachability of a boundary, occupation realizability, and support containment in reachable closure remain distinct.

### 196.7. A primitive interior-face fixture and the precise prefix quantifier

For a separate game use Alice edges $X_\theta,X_{\theta-1}:A\to B$, $R:B\to A$, and $L:A\to A$, with matrices $M_X^1(\theta),M_X^1(\theta-1),M_R,M_L$ from (195.1)–(195.2), **without** preparation fees on the two $X$ moves. Bob is the same complete three-state graph. Alice's adjacency $\begin{pmatrix}1&2\\1&0\end{pmatrix}$ has positive square $\begin{pmatrix}3&2\\1&2\end{pmatrix}$, so both physical graphs are primitive. Every edge obeys the cap $0$; the diagonal sum is zero for $X,R$ and $-3$ for $L$. The actual word $L$ followed by $X/R$ rotation on $y=0$ gives rate $0$, so the exact physical value is again $0$.

**Proposition 196.6 (A specified face can fail after every finite prefix).** For $c\in K$, $0<c<1$, the reference $c(t,c)$ driven by the same phase-zero $X/R$ rotation has a uniform tight face law and recurrent slack matrix

$$
\Delta_c=\begin{pmatrix}0&0&1-c\\0&0&1-c\\c&c&0\end{pmatrix}.
\tag{196.10}
$$

After a finite actual prefix ending at $A$, write its row, up to a common scalar, as $(0,x,y)$. Under this fixed suffix its limiting physical height is exactly

$$
y_\infty=\operatorname{clip}_{[0,1]}\bigl(y-\min(0,x)\bigr).
\tag{196.11}
$$

For $c=1/2$ no finite legal actual prefix after which this suffix is legal can make the suffix's occupation limit equal the supplied $y=1/2$ reference law. This conclusion concerns the displayed suffix; it does not exclude that occupation as a limit of other infinite words.

*Proof.* For $X_\delta$ at $c(t,c)$ the slack matrix is

$$
\begin{pmatrix}
0&b_\delta-t&1-c\\
t-a_\delta&0&1+t-c\\
c&1+c-t&0
\end{pmatrix},
$$

and for $R$ it is $\begin{pmatrix}0&1-t&1-c\\t&0&1+t-c\\c&1+c-t&0\end{pmatrix}$. Closed branch minima and irrational recurrence give (196.10). Its zero components are $\{0,1\}$ and $\{2\}$, and its shortest-path matrix is itself. If the actual row is $s\mathbf1+(0,x,y)$, then subtracting $C(0)=c(0,c)$ gives $d=(s+c/3)\mathbf1+(0,x,y-c)$. Put $u=s+c/3+\min(0,x)$ and $v=y-\min(0,x)$. Formula (196.3) gives

$$
h_0=h_1=u+\min(0,v),\qquad
h_2=u+\min(v,1)-c.
$$

The translated face therefore has $x$-coordinate $t$ and height $c+h_2-h_0=\operatorname{clip}_{[0,1]}(v)$, proving (196.11). After $L$ specifically,

$$
d=h=(-1+c/3,-1+c/3,-1-2c/3).
$$

This offset is nonconstant, total suffix loss is zero, and the actual row remains on $y=0$. At $c=1/2$ the exact offset is $(-5/6,-5/6,-4/3)$.

Put $\mathcal R=\mathbb Z[\theta]=\mathbb Z[\sqrt2]$. Within **each** physical matrix, the difference of any two entries lies in $\mathcal R$: the apparent thirds are a common scalar modulo $\mathcal R$. Thus the first finite literal row has all coordinate differences in $\mathcal R$. If a finite row has this property, subtracting the two selected minimizing-parent candidates in its next update preserves it. Induction proves $x,y\in\mathcal R$ after every nonempty finite prefix. Taking a minimum or clipping selects one of finitely many elements of $\mathcal R$, so (196.11) belongs to $\mathcal R$. But $1/2\notin\mathcal R$, by rational independence of $1,\sqrt2$ and integrality of their coefficients. Corollary 196.2 therefore excludes equality of these occupation laws, not merely pointwise phase equality.

For completeness the empty prefix has an infinite initial row, outside the finite-row formulation of (196.11). Its first $X_\theta,R$ pair produces actual phases $(1,1)$ and reference phase $t_0=\theta$. The same calculation with reference start $t_0$ gives $y_\infty=\operatorname{clip}_{[0,1]}(y-\min(0,x-t_0))=1$, so it too fails to select $c=1/2$. Prefixes ending at $B$ do not admit this suffix until an actual $R$ has been included. $\square$

One may add the four charged preparation loops and charged identity loop from §195 at $A$. Their phase differences still belong to $\mathcal R$, and the actual prefixes (195.5) make the reachable phases dense in $[0,1]^2$. Thus the entire $y=1/2$ reference support lies in reachable closure, while the same fixed-suffix exclusion holds after every finite prefix. This is compatible with cap equality and says nothing against infinitely many changing preparation stages or arbitrary near-optimal words.

### 196.8. Source overlap, independent audit and remaining scope

The endpoint recurrence, complete-matrix bounded transfer, compact stationary-support argument, assignment telescope and sufficient face-circulation certificates are antecedents: see the [base volume, §§2 and 27](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md), [continuation III, §§181–183](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_III.md), and §195 above. Section 195 already supplies this eleven-edge physical game, its exact value, boundary classification, uniform rotation covering estimate, and failure of volume-density and finite-atomic certificates. Those conclusions are not claimed anew.

The added results are the exact recurrent-slack vector and its iff test, the selected physical translation and exact total loss, the uniform physical $72/n$ shadowing estimate, realizability of **every** classified mixture from the prescribed literal starts, and the separate interior-face fixed-suffix obstruction despite dense reachable closure. These results are `repo-derived` from the supplied `proof.txt`, with ordinary mathematical proofs independently audited for this append. No exhaustive literature-priority claim is made. The external question is literature-attested in Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §6](https://arxiv.org/html/2603.21449v1#S6).

The audit reads the researcher's `proof.txt` and `replay.py` without changing them and reads the shared Theory source at the exact pin above with `GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`. Its independent exact replay is recorded separately. Finite replay corroborates fixture arithmetic; the infinite-time conclusions rest on the displayed proofs. No build, Lean/kernel verification, Git change, worktree, publication or oracle is part of this audit.

Unrestricted Q6.1, general field membership, completeness of finite face certificates, existence of arbitrary recurrent atlases, and reachability of a specified occupation by **arbitrary** infinite Alice words are not settled by this section. In particular the fixed-suffix arithmetic obstruction is not a new obstruction to the original closed-cap value problem.

## 追加锚（本行以下为增补区）

## 197. Sparse physical support, recurrent permutation transport and the projected occupation

This draft continues §196 at Theory source pin `d84a0912f6f5aa0cee8dabf015d5a3cf171b1ce5`. It extends its conditional attraction theorem to actual sparse Bob support at every physical step, with a supplied time-dependent tight assignment sequence. It also gives a nonatomic primitive sparse game using the original §195 rotation matrices. No finite atlas is a hypothesis of the abstract theorem, and no earlier manuscript bytes or conclusions are changed.

Alice still fixes one whole legal physical word before Bob chooses a whole legal responding walk. Bob retains his physical vertex and has a free terminal vertex. Occupations below keep the prescribed actual prefix. The original exact-value and field-membership questions for arbitrary primitive graph pairs remain those of Meyerovitch and Young, [arXiv:2603.21449v1, §6](https://arxiv.org/html/2603.21449v1#S6).

### 197.1. Actual infinite entries and complete-prefix feasibility

Let both physical graphs be finite and primitive, with $d$ Bob states and finite physical edge-pair payoffs. Define $M_e(i,j)$ as the minimum over actual parallel Bob edges $i\to j$, and set it to $+\infty$ if there is no such edge. The literal prescribed-start row is zero at that start and infinite elsewhere. At each complete physical prefix its update and free-endpoint payoff are

$$
F_e(S)_j=\min_i\{S_i+M_e(i,j)\},\qquad W(S)=\min_j S_j.
\tag{197.1}
$$

Splitting whole responding walks at their last edge proves this identity. In particular it does not restart Bob, insert transitions, or change the offline order of optimization.

Choose a positive integer $L$ for which Bob's $L$th Boolean adjacency power is everywhere positive. After any legal physical prefix of length at least $L$, all literal endpoint scores are finite, for every prescribed Bob start. This follows from actual responding paths and finite paired payoffs, independently of the fixed Alice letters. The prefix and the proposed suffix must be legal as one complete Alice walk; its actual cost and duration are retained.

If $p_-,p_+$ are the least and greatest physical payoffs, every actual row, and every trajectory from a finite virtual row, satisfies after $L$ steps

$$
\min A(n-L)+Lp_-\le A_j(n)\le\min A(n-L)+Lp_+,
\qquad \operatorname{osc} A(n)\le L(p_+-p_-).
\tag{197.2}
$$

For the upper bound, choose a least-score predecessor at time $n-L$ and one actual length-$L$ Bob path to each destination. Every response gives the lower bound on its final $L$ edges. Thus eventual compactness of centered rows follows at original physical times; this argument does not block the dynamics.

### 197.2. Extended recurrent slacks in moving coordinates

After a complete feasible prefix let $A(0)$ be the finite actual row. Fix one legal infinite physical Alice suffix $e_n$ and a finite reference trajectory $C(n+1)=F_{e_n}(C(n))$. Supply tight permutations from sources to destinations satisfying

$$
C_{\sigma_n(i)}(n+1)=C_i(n)+M_{e_n}(i,\sigma_n(i))\qquad\text{for every }i,n.
\tag{197.3}
$$

These permutations are additional data, not a consequence of primitivity alone. They may vary with time. Set $P_0=\mathrm{id}$, $P_{n+1}=\sigma_n\circ P_n$, and use the convention $(Pz)_{P(i)}=z_i$. Define

$$
\begin{aligned}
d_i&=A_i(0)-C_i(0),\\
D_i(n)&=A_{P_n(i)}(n)-C_{P_n(i)}(n),\\
a_{ij}(n)&=C_{P_n(i)}(n)+M_{e_n}(P_n(i),P_{n+1}(j))
                         -C_{P_{n+1}(j)}(n+1).
\end{aligned}
\tag{197.4}
$$

Only finite reference quantities are subtracted. Thus missing transitions give actual $+\infty$, $a_{ij}(n)\ge0$, $a_{ii}(n)=0$, and relabelling the literal update gives exactly

$$
D_j(n+1)=\min_i\{D_i(n)+a_{ij}(n)\}.
\tag{197.5}
$$

Assume the supplied extended recurrent matrix satisfies

$$
\Delta_{ij}\in[0,+\infty],\qquad
a_{ij}(n)\ge\Delta_{ij}\quad\text{for every }n,\qquad
\liminf_{n\to\infty}a_{ij}(n)=\Delta_{ij}.
\tag{197.6}
$$

A finite minimum must recur arbitrarily late, and its recurrence need not be simultaneous with other entries. An infinite $\Delta_{ij}$ means absence at every suffix time. Global infima without recurrence, or a liminf without the all-time lower bound, do not give this hypothesis. Known finite exceptions may first be included in the actual/reference prefix, with the data recomputed for the remaining suffix.

**Theorem 197.1 (Sparse recurrent transport).** With extended directed shortest-path distances, including the empty path,

$$
D_j(n)\downarrow h_j:=\min_i\{d_i+\operatorname{dist}_{\Delta}(i,j)\}.
\tag{197.7}
$$

Every $h_j$ is finite and $\min_j D_j(n)=m:=\min_i d_i$ at every time. If $\mu$ denotes arithmetic mean and $h^0=h-\mu(h)\mathbf1$, then

$$
\left\|A(n)-\mu(A(n))\mathbf1-C(n)+\mu(C(n))\mathbf1-P_nh^0\right\|_\infty\longrightarrow0.
\tag{197.8}
$$

Actual projective tracking holds exactly when every vertex is zero-$\Delta$ reachable from $\{i:d_i=m\}$. Tracking from every finite input row holds exactly when the zero graph is strongly connected; this does not assert physical reachability of every finite row. If $d$ and all finite $\Delta$ entries belong to an effective ordered field $K$, the limit is computed by finite exact shortest-path arithmetic retaining the infinite entries. There is no atlas premise or general rate assertion.

*Proof.* The zero diagonal in (197.5) makes each coordinate nonincreasing. Nonnegative slacks preserve the lower bound $m$ and a coordinate attaining $m$ remains there. Thus all coordinates have finite limits $\ell_j$. For finite $\Delta_{ij}$ choose $n_k\to\infty$ with finite $a_{ij}(n_k)\to\Delta_{ij}$. Equation (197.5) gives $\ell_j\le\ell_i+\Delta_{ij}$. Iterating along finite paths and using $\ell_i\le d_i$ gives $\ell_j\le h_j$.

Conversely $h\le d$ and $h_j\le h_i+\Delta_{ij}$. If $D(n)\ge h$, every candidate in (197.5) is at least $h_j$; an infinite candidate satisfies this automatically. Induction gives $D(n)\ge h$, proving (197.7). Nonnegative cycles can be removed, so a finite shortest path has at most $d-1$ edges. Its value equals $m$ precisely for a zero path from an initial minimum. If the zero graph is not strongly connected, put $d_i=0$ at a vertex unable to reach some $j$, and put all other entries equal to one; then $h_j>0$. This proves both reachability assertions. Centering and undoing $P_n$ give (197.8); permutations preserve the norm of $h^0$, proving the tracking equivalence. Finite shortest paths prove the field assertion. $\square$

Physical differences need not converge when $P_n$ varies. It is the transported discrepancy that converges monotonically. Payoffs in $K$ alone do not establish that the recurrent minima belong to $K$.

### 197.3. The closed cap and the exact physical projection test

Assume additionally the all-original-edges cap

$$
\mu(F_eS)-\mu(S)\le\Lambda+U(\operatorname{dst}e)-U(\operatorname{src}e)
\quad\text{for all finite }S\text{ and every physical }e,
\tag{197.9}
$$

with equality along $C$. Finite-cost assignments still prove their usual column-sum inequalities with sparse matrices. Since means are permutation invariant, the nonnegative total actual suffix loss is exactly

$$
\sum_{n\ge0}\left[\Lambda+U(v_{n+1})-U(v_n)
-\mu(A(n+1))+\mu(A(n))\right]=\mu(d)-\mu(h).
\tag{197.10}
$$

Each summand is $\mu(D(n))-\mu(D(n+1))$, so this is the exact min-plus difference telescope. It is a suffix total, with the prefix already retained in $A(0)$. Bounded spread and reference equality give $W=N\Lambda+O(1)$ at every sufficiently large physical horizon, including the prefix. Applying the upper cap after the initial $L$ edges of arbitrary words gives the matching global bound. Thus the original value is $\Lambda$, including equality at the closed cap. Finite total loss need not mean eventual exact tightness.

**Corollary 197.2 (Lifted and physical occupations).** Let $x_n=C(n)-\mu(C(n))\mathbf1$. If the reference empirical measures of $(e_n,x_n,P_n)$ converge to $\nu$, the actual empirical measures with $P_n$ adjoined converge to $\tau_*\nu$, where

$$
\tau(e,x,P)=(e,x+Ph^0,P).
\tag{197.11}
$$

The same assertion holds on every subsequence with a reference lifted limit. Lifted equality $\tau_*\nu=\nu$ holds exactly when $h^0=0$. If $\pi$ forgets $P$, physical equality instead has the exact criterion

$$
\sum_P (T_{Ph^0})_*\nu_{e,P}=\sum_P\nu_{e,P}
\quad\text{for every physical edge }e,
\qquad T_v(x)=x+v,
\tag{197.12}
$$

where $\nu_{e,P}$ are the finite, unnormalized coordinate measures of each edge/label fiber. The selected physical law $\pi_*\tau_*\nu$ is a stationary zero-loss occupation on the original closed physical relation.

*Proof.* Equation (197.8), compactness from (197.2), and uniform continuity transfer empirical limits by (197.11). Conditional bounded coordinate means on any positive-mass label force $Ph^0=0$ if the lifted law is unchanged. Forgetting labels gives exactly (197.12). Actual source-target test sums telescope to bounded endpoint terms, giving physical stationarity. Each column update is a finite minimum of its allowed affine candidates, hence continuous. Its continuous nonnegative loss has vanishing mean by (197.10), giving support on the original closed zero-loss relation. $\square$

This does not promise a unique occupation when the reference lacks one. A physical reference marginal alone need not determine its correlations with $P$. Nor is an autonomous stationary lift on $(e,x,P)$ asserted if the selected $\sigma_n$ is not determined by those data; an additional transition mark can record it when needed.

Equivalently, the exact physical criterion is, for each $e$ and all real coordinate vectors $t$,

$$
\sum_P\bigl(e^{\mathrm i\langle t,Ph^0\rangle}-1\bigr)
       \int e^{\mathrm i\langle t,x\rangle}\,d\nu_{e,P}(x)=0.
\tag{197.13}
$$

Uniqueness of characteristic functions proves this equivalence. On compact support, comparison of all polynomial moments is equivalent as well. A nonzero $\sum_P\nu_{e,P}(\mathbb R^d)Ph^0$ is a first-moment obstruction, but its vanishing does not suffice. Differently labelled translations can exchange mass: on the centered line $(x,-x)$, take $h^0=(1,-1)$, one half of the mass uniformly on $x\in[0,1]$ with label identity and the other half uniformly on $[1,2]$ with label swap. The shifts $+1,-1$ exchange the intervals and preserve the physical law while changing the lifted law. This is a measure-level illustration, with no physical realization claim for these prescribed conditionals. In particular a fixed-shift mean argument cannot replace (197.12).

### 197.4. Optional finite exact verification

Theorem 197.1 requires neither an atlas nor a finite parametrization of $\nu$. If a finite lifted $K$-polyhedral description is supplied, covering every suffix time, with finite affine slacks on closed pieces, missing arcs kept infinite, and arbitrarily-late dense relative-interior recurrence on every selected piece, exact closed linear optimization computes $\Delta$. The stated coverage and recurrence verify (197.6), including unattained boundary minima. One-time singleton visits belong to the finite prefix. Base density by itself does not prove recurrence in an arbitrary permutation lift.

Theorem 197.8 gives the finite equality test for supplied polyhedral occupation measures, including mixtures of different dimensions.

### 197.5. A nonatomic sparse primitive extension of the original rotation family

Keep exactly the eleven Alice edges and matrices $M_e$ of §195.1, including all preparation fees, the same modes $A,B$, and $\theta=\sqrt2-1$. Bob now has nine states $(i,r)\in\{0,1,2\}\times\mathbb Z/3$. Its only edges are

$$
\begin{aligned}
(i,r)&\longrightarrow(j,r+1),&\text{payoff }&M_e(i,j),\\
(i,r)&\longrightarrow(j,r),&\text{payoff }&M_e(i,j)+1.
\end{aligned}
\tag{197.14}
$$

There are $54$ Bob edges, $27$ absent ordered pairs and $594$ finite payoffs in $\tfrac13\mathbb Z[\sqrt2]$. Other entries are actual $+\infty$. Alice's adjacency is the original $\begin{pmatrix}6&4\\1&0\end{pmatrix}$, with positive square. Bob's adjacency is $J_3\otimes H$, where $H(r,s)=1$ for $s=r,r+1$. Its square is positive and its first power has missing entries, so its primitive exponent is exactly two. All durations are one.

Let the fiber matrix be $\beta(r,r+1)=0$, $\beta(r,r)=1$, and $+\infty$ otherwise. Whole Bob walks are exactly pairs of base and fiber walks; hence for every physical word of length $N$ and prescribed start $(i_0,r_0)$,

$$
A^{\rm prod}_w(j,s)=A^{\rm base}_w(j)+f_N^{r_0}(s).
\tag{197.15}
$$

The fiber free-endpoint minimum is zero at every horizon by advancing throughout. Thus the payoff of every Alice word equals its original §195 payoff exactly. In particular $V=0$, with the same $-5/3\le H_N\le4$ from $(A,(0,0))$ for every $N\ge1$. Other prescribed starts and free starts have the same value.

Take the actual prefix $LL$ from $(A,(0,0))$. After one edge only six scores are finite; after two all nine are finite. A fiber walk of length $N$ with $\ell$ stays has displacement $N-\ell$ and cost $\ell$. For $N\ge2$ its minimum endpoint cost is the least residue

$$
f_N(s)=(N-s)\bmod3\in\{0,1,2\},\qquad
A(0)_{i,r}=-2+f_2(r),\qquad f_2=(2,1,0).
\tag{197.16}
$$

Use reference $C(0)_{i,r}=c(0,1)_i$, constant in $r$, with $c$ from §195.1. Use precisely the original boundary $X/R$ rotation: at move phase $t_k=\{k\theta\}$ choose $X_\theta$ below $q=1-\theta$ and $X_{\theta-1}$ otherwise, then take the physical $R$. At every reference step the tight source-to-destination assignment and its transported label are

$$
\sigma_n(i,r)=(i,r+1),\qquad P_n(i,r)=(i,r+n).
\tag{197.17}
$$

Although $\sigma$ is constant here, $P_n$ is time dependent. Fixed mode relabellings cannot make the selected assignments coherent: an $X/R$ round trip acts at $A$ by the nonidentity shift by two, which relabelling only conjugates.

**Proposition 197.3 (Sparse irrational rotation and projection obstruction).** This reference satisfies (197.6) at original physical times, with

$$
\begin{gathered}
\Delta_{(i,r),(j,s)}=(\Delta_X)_{ij}+b(r,s),\qquad
\Delta_X=\begin{pmatrix}0&0&0\\0&0&0\\1&0&0\end{pmatrix},\\
b(r,r)=0,\qquad b(r,r-1)=1,\qquad b(r,r+1)=+\infty.
\end{gathered}
\tag{197.18}
$$

Its exact limiting discrepancy and centered shift are

$$
h_{i,r}=-\frac83+f_2(r),\qquad
h^0_{i,r}=f_2(r)-1=(1,0,-1)_r.
\tag{197.19}
$$

The reference lifted occupation is the embedded original nonatomic $\nu_X$ with independent uniform label among the three $P$ values. The actual lifted law is its image under (197.11); the physical law is the mixture of its three cyclic fiber translations and differs from the reference physical law. The exact suffix loss is $2/3$, while both trajectories have physical payoff rate zero at all horizons.

*Proof.* The transported slacks factor as $a_{(i,r),(j,s)}(n)=a^X_{ij}(n)+b(r,s)$. The original physical-step base slacks are the matrices in §196.4; their closed minima are $\Delta_X$. Thus all $27$ infinite entries in (197.18) are retained, and the entrywise lower bounds hold. To check recurrence in the lift, $X$ input times are $n=2k$ with label $2k\bmod3$. Fixing that label fixes $k\bmod3$, and phases on this subsequence rotate by $3\theta$, which is irrational. They are uniformly distributed and visit each branch arbitrarily late densely. At $R$ inputs, $n=2k+1$ and phase $t_{k+1}$ give the same argument. This proves lifted recurrence, including approaches to the never-attained closed seam $t=1$, and identifies the reference lifted law and label weights.

The base initial discrepancy is $(-5/3,-5/3,-8/3)$ and the full discrepancy adds $f_2(r)$. The base zero graph is strongly connected, so its minimum $-8/3$ reaches every $i$ at fixed $r$. Also $f_2(s)\le f_2(r)+b(r,s)$; its nontrivial finite inequalities are $2\le1+1$, $1\le0+1$ and $0\le2+1$. Thus the proposed $h$ is a lower barrier below $d$, attained by zero paths at fixed $r$, proving (197.19). Its three zero components are indexed by $r$. Now $\mu(d)=-1$, $\mu(h)=-5/3$, giving suffix loss $2/3$.

The global cap is $\Lambda=0$, $U=0$: sum the candidates $(i,r)\to(i,r+1)$. Their mean increment is zero on $X,Y,R$ and minus one on $L$ and preparations, exactly as in the original family. The value assertion also follows directly from (197.15). Writing $g_p(r)=((p+2-r)\bmod3)-1$, the limiting centered physical row on label $p$ is $c(t,1)_i+g_p(r)$. The base estimate in §196.5 gives error at most $72/n$ for every physical suffix horizon $n\ge174$. It estimates this oscillating translated row, rather than the unshifted reference.

Finally define the continuous, label-free statistic

$$
J(z)=\frac19\sum_{i,r}\left(z_{i,r}-\frac13\sum_s z_{i,s}\right)^2.
\tag{197.20}
$$

It is zero on every reference row, whereas exact (197.15) makes it $2/3$ on every actual row after $LL$, since the fiber contrasts are cyclic permutations of $(1,0,-1)$. Thus the physical projected laws differ. The mean shift cancels after averaging labels, so a first-moment test would miss this obstruction. All component face laws are nonatomic by irrational equidistribution. $\square$

This example has an actual primitive sparse Bob graph, a prescribed feasible prefix, genuine irrational score occupations and nontrivial permutation transport. It keeps the original rotation matrices rather than replacing the source by an abstract continuous system. Its occupation obstruction occurs at the same attained closed cap and therefore is not a negative answer to the original value problem.

### 197.6. A primitive sparse irrational rotation with a tight loop swap

The following claims supplement the sparse transported recurrent-slack theorem above. Write $\bar S=S-\mu(S)\mathbf1$, with arithmetic mean over all physical Bob states. All times below are original physical times. The base matrices and closed guards are those of §§195–196 in Theory IV at source pin `d84a0912f6f5aa0cee8dabf015d5a3cf171b1ce5`.

Put $K=\mathbb Q(\sqrt2)$, $\theta=\sqrt2-1$, $q=1-\theta$ and $H=10$. Alice has exactly $X_\theta,X_{\theta-1}:A\to B$, $R:B\to A$, and $L,T:A\to A$. Use $M_X^0(\delta),M_R,M_L$ from (195.1)–(195.2), and set $M_T(i,i)=0$, $M_T(i,j)=H$ for $i\ne j$. Bob's six vertices are $(i,s)$, $0\le i\le2$, $s\in\mathbb Z/2$, with physical payoff matrices

$$
\widehat M_e((i,s),(j,t))=
\begin{cases}
M_e(i,j),&t=1-s,\\
H,&t=s,\ j=i,\\
+\infty,&t=s,\ j\ne i.
\end{cases}
$$

Thus Bob has 24 of the 36 possible transitions. His adjacency, in layer order, is $\left(\begin{smallmatrix}I_3&J_3\\J_3&I_3\end{smallmatrix}\right)$; its square is positive. Alice's multiplicity adjacency is $\left(\begin{smallmatrix}2&2\\1&0\end{smallmatrix}\right)$ and also has positive square. Both physical graphs are primitive with exponent two.

**Proposition 197.6 (Closed slacks and the exact transported layer gap).** Prescribe initial vertices $(A,(0,0))$ and the actual prefix $LL$. Its endpoint row, ordered by layers, is

$$
A(0)=(-2,-2,-2;H-1,H-1,H-1).
$$

Start the finite comparison at $B(0)=(c(0,1),c(0,1))$, where $c(t,1)=(-(t+1),2t-1,2-t)/3$. In triple $k\ge0$, use $X_\theta$ if $t_k=\{k\theta\}<q$, and $X_{\theta-1}$ otherwise, followed by the actual edges $R,T$. The reference is duplicated on the layers: its input phase is $t_k$ at $X$ and $t_{k+1}$ at both $R,T$.

The assignment $S(i,s)=(i,1-s)$ is tight at every suffix edge. With $P_n=S^n$ and $P_0=I$, the transported recurrent slack matrix is

$$
\Delta=\begin{pmatrix}\Delta_X&\Gamma\\\Gamma&\Delta_X\end{pmatrix},\qquad
\Delta_X=\begin{pmatrix}0&0&0\\0&0&0\\1&0&0\end{pmatrix},
\qquad
\Gamma_{ij}=\begin{cases}\gamma_i,&i=j,\\+\infty,&i\ne j,\end{cases}
$$

$$
\gamma_0=\gamma_2=H-q/3,\qquad \gamma_1=H-2\theta/3,
\qquad \delta_*:=\min_i\gamma_i=H-2\theta/3>0.
$$

Every finite entry is an all-time lower bound and its arbitrarily late recurrent infimum; every infinite entry is always absent. The exact limit is

$$
D_{i,s}(n):=A(n)_{P_n(i,s)}-B(n)_{P_n(i,s)}\downarrow h_{i,s},
\qquad
h_{i,0}=-8/3,\quad h_{i,1}=-8/3+\delta_*.
$$

No fixed relabelling at each Alice mode turns the selected assignments into identity: the nonidentity permutation on the $T$ loop would have to be conjugate to identity.

*Proof.* Two $L$ toggles reach every layer-zero destination with cost $-2$. A layer-one destination requires one toggle and one self-loop, of cost $H-1$; two self-loops cost $2H$. This proves the literal prefix from the prescribed start, without restarting Bob.

For $X_\delta$ the within-transported-layer slacks at input phase $t$ are exactly

$$
\begin{pmatrix}0&b_\delta-t&0\\t-a_\delta&0&t\\1&1-t&0\end{pmatrix},
\quad
a_\delta=\max(0,-\delta),\quad b_\delta=\min(1,1-\delta),
$$

on the closed intervals $[0,q]$ and $[q,1]$ respectively. For $R$ they are $\left(\begin{smallmatrix}0&1-t&0\\t&0&t\\1&2-t&0\end{smallmatrix}\right)$ on $[0,1]$. Their closed minima give $\Delta_X$, including the $2\to1$ contact at $t=1$. At $T$ the diagonal slack is zero and every off-diagonal slack is $H+c_i(t,1)-c_j(t,1)\ge H-1$, so $T$ changes neither the reference nor these minima.

A physical self-loop is a crossing between transported layers, at the same base index only. Its slack is $H-M_e(i,i)$. The two $X$ diagonals are $(-\delta,2\delta,-\delta)/3$, and $R,T$ have zero diagonal. Their maxima give the displayed $\gamma_i$. In particular $2\theta>q$ gives the stated true minimum. These positive slacks also verify that physical self-loops never defeat the selected reference assignment.

At input position $r=0,1,2$ of triple $k$, $P_{3k+r}=S^{k+r}$. Each subsequence $t_{2\ell+\epsilon}$ is an equidistributed irrational rotation by $2\theta$. The same holds after the phase advance used at $R,T$. Thus each selected branch with either permutation label is visited arbitrarily late densely in its relative interior. All the closed minima, including seam minima not attained exactly, are consequently recurrent in the lift.

Initially the differences are $(-5/3,-5/3,-8/3)$ in layer zero and $(H-2/3,H-2/3,H-5/3)$ in layer one. Their layer minima are $m_0=-8/3$ and $m_1=m_0+H+1$. The zero graph of $\Delta_X$ is strongly connected, so distances within a layer are zero. A crossing costs at least $\delta_*$, and zero paths to and from base index $1$ attain that cost. The sparse transported shortest-path theorem therefore gives $h=(m_0\mathbf1_3;(m_0+\delta_*)\mathbf1_3)$, since $m_1>m_0+\delta_*$. $\square$

### 197.7. Cap equality, nontracking and the two physical projection outcomes

Let $\eta$ be the unlabelled reference edge/input-centered-row law of $B$. Its row chart is $b(t)=(c(t,1),c(t,1))$. It assigns parameter density $dt/3$ to $X_\theta$ on $[0,q]$, $X_{\theta-1}$ on $[q,1]$, and each of $R,T$ on $[0,1]$. Endpoint choices have zero measure. In the lifted reference law, each of these pieces has half its mass at each of $P=I,S$.

**Proposition 197.7 (Unequal and equal unlabelled laws with nonzero paired offset).** Define the centered layer vector

$$
u=\bigl((-\delta_*/2)\mathbf1_3;(+\delta_*/2)\mathbf1_3\bigr),
\qquad \tau_v(e,z)=(e,z+v).
$$

For the single actual prefix and suffix in Proposition 197.6,

$$
\bar A(n)-\bar B(n)-P_nu\longrightarrow0,
\qquad
\eta_A=\tfrac12(\tau_u)_*\eta+\tfrac12(\tau_{-u})_*\eta\ne\eta.
$$

Indeed the difference of the layer-one and layer-zero coordinate means is zero under $\eta$ and has law $\tfrac12\delta_{\delta_*}+\tfrac12\delta_{-\delta_*}$ under $\eta_A$. The paired centered discrepancy has sup norm tending to $\delta_*/2$ and oscillation tending to $\delta_*$.

In contrast, put $h^-=(\delta_*\mathbf1_3;0\mathbf1_3)$ and

$$
C^-(n)=B(n)+P_nh^-.
$$

This is another exact potential-tight reference for the same physical word. Its unlabelled empirical law is exactly $\eta_A$, while

$$
\bar A(n)-\bar C^-(n)-2P_nu\longrightarrow0.
$$

Thus its paired discrepancy has limiting sup norm $\delta_*$ and oscillation $2\delta_*$; its permutation-labelled occupation differs from the actual labelled occupation. The game nevertheless has exact value and global mean cap zero, with total actual suffix loss

$$
\mu(D(0))-\mu(h)=\frac76+\frac\theta3.
$$

Adding any $\lambda\in K$, $\lambda>0$, to every legal physical payoff gives exact value and cap $\lambda$, preserving all centered distinctions and this loss.

*Proof.* The transported limit and the occupation pushforward statement of the abstract theorem give the first convergence. Parity equidistribution proved above makes the two translates equally weighted conditional on every original physical edge and phase branch. The layer-mean statistic proves inequality of the first pair of laws.

Relative to $C^-$, transported slacks are $a_{ij}(n)+h^-_i-h^-_j$. Within layers they are unchanged; on a crossing their change is $\pm\delta_*$. Every finite crossing slack is at least $\delta_*$, so all new slacks are nonnegative, with the same zero selected assignment. This proves exact reference tightness on the closed guards. Its centered offset from $B$ is $-P_nu$, so forgetting $P$ interchanges the two equally weighted translates. Its physical law therefore equals $\eta_A$. The actual relative limit is $m_0\mathbf1+h^+-h^-$, where $h^+=(0\mathbf1_3;\delta_*\mathbf1_3)$; its centered version is $2u$. Conditioning on either positive-mass permutation label gives distinct coordinate means, proving labelled inequality.

For every finite physical row, the layer-swap assignment bounds the mean increment by zero on $X,R,T$ and by $-1$ on $L$. This holds on every original Alice edge, independently of the reference. Every two-edge actual row is finite and has mean at most $2H=20$, so all words have free-end payoff at most $20$ thereafter. Conversely the lower barrier $D(n)\ge h$ gives $W(A(n))\ge-2/3-8/3=-10/3$ along the chosen suffix. Hence the original all-horizon value is zero. The reference has constant mean; permutation invariance of the arithmetic mean gives the loss telescope. Using $\mu(D(0))=(H-3)/2$ and $\mu(h)=-8/3+\delta_*/2$ yields the stated exact loss. A scalar payoff shift adds $\lambda$ times the full physical horizon to every walk, including both prefix edges and every $R,T$, proving the positive-cap assertion. $\square$

### 197.8. A finite exact criterion after forgetting the permutation

**Theorem 197.8 (Mixed-dimensional polytope comparison).** Suppose the supplied lifted reference occupation is a finite sum of measures

$$
w_\alpha\,(e_\alpha,\phi_\alpha,P_\alpha)_*
\bigl(\mathbf1_{Q_\alpha}\,dy\bigr),
$$

where $Q_\alpha\subset\mathbb R^{r_\alpha}$ is a bounded full-dimensional $K$-polytope, $\phi_\alpha$ is an injective affine $K$-map into the physical centered score space, and $w_\alpha\ge0$ lies in $K$. For $r_\alpha=0$ the convention is a point mass. Densities are specified in these intrinsic parameter coordinates. Assume the abstract theorem's hypotheses and exact $K$ initial differences and finite recurrence minima, allowing its always-absent infinite arcs. Then equality of the actual and reference **unlabelled physical** occupations for this prefix and suffix is decidable by finite exact ordered-$K$ arithmetic.

*Proof.* Compute $h$ by extended shortest paths and set $h^0=h-\mu(h)\mathbf1$. The abstract occupation formula replaces each actual image chart by $\phi_\alpha+P_\alpha h^0$ and then forgets $P_\alpha$; for the reference forget $P_\alpha$ directly. It remains to compare two explicit finite measures.

Process each physical edge separately. Group the two lists of image polytopes by dimension and full affine span, using exact Gaussian elimination. These groups define mutually singular measure components. Indeed distinct equal-dimensional spans intersect in smaller dimension and give those intersections zero measure; a higher-dimensional component gives every lower-dimensional span zero measure. Remove the finitely many such null intersections and lower-dimensional spans from the appropriate components to obtain disjoint carriers. This argument includes lower-dimensional terms situated in the interiors, as well as on the boundaries, of larger polytopes. Equality is therefore equivalent to equality group by group.

Dimension-zero groups reduce to sums of weights at identical points. For a positive-dimensional group choose a common affine $K$-coordinate chart of its span. If an input chart has linear coordinate matrix $T$, its density becomes $w_\alpha/|\det T|\in K$. These are coordinate Lebesgue densities; no Euclidean Hausdorff-volume conversion is required.

Overlay the finitely many relative facet hyperplanes in that span. On every full-dimensional open arrangement cell all polytope indicators are constant, so compare the sums of their transformed densities. This is a finite test: enumerate sign patterns and decide open-cell feasibility by exact linear programming, for example by maximizing a common strict-inequality margin in a box strictly containing all supports. A positive margin identifies a nonempty open cell. Differences confined to arrangement boundaries have zero measure in this group; all explicitly supplied lower-dimensional terms are already tested in their own groups. The density tests are thus necessary and sufficient. $\square$

The abstract theorem is needed here to identify the actual translated measure and compute $h$. Comparison of the two represented measures, including mixed dimensions and overlaps, is otherwise independent of the attraction theorem. This criterion asks about the supplied law, prefix and suffix; it supplies no search for a different realizing suffix or an arbitrary recurrent atlas.

### 197.9. Quantitative recurrence and physical row convergence

**Lemma 197.9 (Uniform-window estimate).** In the abstract transported recurrence on $d$ coordinates, suppose that for each $\varepsilon>0$, every window of $N(\varepsilon)$ steps contains, for every finite $\Delta_{ij}$, a time with $a_{ij}\le\Delta_{ij}+\varepsilon$. Then

$$
0\le D_j(n)-h_j\le(d-1)\varepsilon
\qquad(n\ge(d-1)N(\varepsilon)).
$$

For the six-state fixture, $N(\varepsilon)=O(\varepsilon^{-1})$, so its transported row error is $O(n^{-1})$ in actual physical time, including every $R,T$. This also bounds the centered row error relative to the translated reference.

*Proof.* The shortest-path lower barrier gives $D\ge h$. Choose a simple path realizing $h_j$ from some initial coordinate; it has at most $d-1$ finite arcs. Since every transported diagonal slack is zero, wait without increasing an upper bound and use the path's arcs in successive windows. The total extra cost is at most $(d-1)\varepsilon$, and later values cannot increase. The empty path covers the zero-length case.

For the fixture every finite slack is affine on one of the fixed positive-length closed branch intervals. A minimum has an inward interval of length at least a fixed positive multiple of $\varepsilon$ on which its slack is within $\varepsilon$ of that minimum; a constant slack uses the whole branch. The parity return is the irrational rotation $2\theta=[0;\overline{1,4}]$. Its bounded continued-fraction coefficients give a uniform hitting bound $O(\varepsilon^{-1})$ for these intervals from every starting phase, by the rational-grid covering argument used in §§195–196. Passing to physical steps changes only the constant. Substituting $\varepsilon=C/n$ with a sufficiently large fixed $C$ proves the row estimate. If $0\le D-h\le a\mathbf1$, its centered sup norm is at most $a$, proving the centered-row assertion. $\square$

Proposition 197.6 uses the sparse, permutation-transported extension of Theorem 196.1, after proving recurrence in this particular lift. Proposition 197.7 additionally uses the abstract occupation pushforward and loss telescope. Theorem 197.8 uses those results only to obtain its two input measures. Lemma 197.9 follows directly from the abstract difference recurrence, lower barrier and shortest-path formula; no finite atlas is needed for its first assertion. The finite replay corroborates arithmetic, not equidistribution or infinite-time convergence. These are ordinary mathematical deductions within the supplied recurrent subclass, not a resolution of unrestricted Q6.1 or general field membership.

### 197.10. Source attribution, exact replay and remaining scope

The original game and question are literature-attested in Meyerovitch and Young. The endpoint recurrence, assignment guard/permutation algebra and cap telescope are already in the inspected local Lean sources `MeyerovitchYoungQ61Complete.lean`, `MeyerovitchYoungQ61AssignmentGuards.lean` and `Q61CompactAssignmentSlack.lean`. The inspected rotation modules concern integrated slack and reflected rigidity. Sections 195–196 supply the original eleven-edge game, its value and boundary laws, the coherent recurrent theorem, the base recurrent matrix and the uniform rotation rate estimate. Those results retain their attribution.

The present extended-infinity recurrence, time-dependent transport, physical projection criterion and sparse nonatomic product are `repo-derived` ordinary mathematical arguments in the accompanying corrected `proof.txt`. The input is preserved as `proof.original.txt`. The standalone exact `replay.py` uses integer pairs in $\mathbb Z[\sqrt2]$ with scores multiplied by three, actual infinite entries, and rational density comparisons. Its observed exit code is zero. It checks all $499$ legal Alice words through length three, including the empty word, from all nine prescribed Bob starts: $4,491$ endpoint comparisons against $845,541$ whole lawful Bob walks. It checks $18$ labelled closed-branch endpoint matrices, exact infinite recurrent entries and shortest paths, $8,192$ physical rotation suffix edges, $8,019$ comparisons with the $72/n$ residual bound, the exact variance obstruction, and $100$ synthetic extended recurrent schedules with independently time-varying permutations. It also checks why recurrence and the global lower bound are both needed, and verifies exact interval projection examples with cancellation. Finite replay corroborates the arithmetic; the displayed proofs establish the infinite-time statements.

An independent Codex CLI audit checked the six-state construction, the projected-law equality and separation, the mixed-dimensional measure comparison and the uniform-window estimate. Its companion replay uses exact quadratic-field arithmetic on 6,144 physical suffix edges and checks tightness of the opposite-layer comparison row throughout.

The abstract result is conditional on the specified actual prefix, suffix, tight assignments and extended recurrence. It does not provide an existence algorithm for those data, require a finite atlas, or classify occupations attainable by arbitrary Alice words. The finite verifier assumes its stated supplied polyhedral data. Unrestricted Q6.1 exact computation and field membership, existence/completeness of arbitrary recurrent atlases or finite face certificates, and unrestricted occupation reachability remain open here.

## 追加锚（本行以下为增补区）

## 198. Literal min-plus orbit nonuniformity and the geometric limits of scalar rounding

This section follows §197 at fixed Theory revision `45b1d91f8dd9cb2052605a3bb2564d8b20841425`. Put $K=\mathbb Q(\sqrt2)$ with its positive real embedding. The new conclusions are explicit obstructions to geometric approximation of actual localized classes and to a suffix-uniform attraction rate. The supporting scalar construction is compared with the already stronger finite-precision results of [Continuation II, §§116–120](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_II.md#116-finite-precision-with-exact-per-edge-baselines); neither sparse-Bob approximation nor its fixed-dimension complexity is claimed anew.

The exact-output obstruction is already [base Theorem 22.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#22-undecidability-of-exact-value-with-a-fixed-payoff-alphabet): no general terminating exact-value algorithm with decidable zero comparison exists, even on the specified primitive fixed-alphabet family under the promise $V\in K$. That repository theorem is distinct from the still-unresolved membership question: does every arbitrary primitive $K$ input have $V\in K$? The present results do not resolve that question.

### 198.1. Original physical semantics and the source's finite-state step

Alice commits to one whole legal physical word $w=e_1\cdots e_n$ in $H$. Bob, knowing that word, chooses one whole legal responding walk in $G$. Both starts and both terminal vertices are free, as in §194.1 and the displayed finite-game definition immediately before Meyerovitch and Young's equation (6). For each actual Alice edge define

$$
M_e(i,j)=\min_{f:i\to j}P(f,e),\qquad
F_e(A)_j=\min_i\{A_i+M_e(i,j)\},\qquad A(0)=\mathbf0.
\tag{198.1}
$$

An absent Bob transition has matrix entry $+\infty$. Splitting responding walks at their last edge proves that $A(w)=F_{e_n}\cdots F_{e_1}(\mathbf0)$ records every terminal Bob cost and $F(w)=\min_j A(w)_j$ is the original offline payoff. Thus $V_n=\max_{|w|=n}F(w)$ and $V=\lim_nV_n/n$. No responding walk is selected online and no endpoint is reset.

Rows are normalized by $A\mapsto A-\min A\,\mathbf1$; finite whole-word matrices by $B\mapsto B-\min_{ij}B_{ij}\,\mathbf1$. A true reachable closure consists of actual finite-word outputs, with the Alice mode retained. Distances below use the sup norm and its induced Hausdorff metric on nonempty compact sets. Whole-word matrix orbits use positive lengths, avoiding the infinite-entry empty product.

The downloaded v1 TeX, `original-source/arxiv_v1_1_.tex`, gives the offline formula at lines 427–435 and Question 6.1 at lines 1213–1215. The preceding prose puts Bob in $H$, but the displayed formula and payoff domain put him in $G$; we follow the formula. The original localized-matrix argument at lines 738–746 takes a powerset of a **finite integer box** and applies pigeonhole; lines 1105–1117 use that finiteness again for follower sets. A bounded $K$ box does not supply the same finite set. The results below test this precise replacement rather than claim a new version of the paper's integer theorem. [Original source](https://arxiv.org/html/2603.21449v1) · [Original questions](https://arxiv.org/html/2603.21449v1#S6)

### 198.2. No coarse uniform modulus for true localized orbits

**Proposition 198.1 (Bounded primitive family with arbitrarily slow orbit-prefix approximation).** Let Alice have one vertex and one loop, and Bob have two vertices with all four transitions, including loops. For $t\in K\cap[0,1]$ use the literal physical matrix

$$
M_t=\begin{pmatrix}0&1\\1&t\end{pmatrix}.
$$

Both primitive exponents are one and all payoffs lie in $[0,1]$. For every $n\ge1$,

$$
M_t^{\otimes n}=\begin{pmatrix}0&1\\1&\min(nt,2)\end{pmatrix},\qquad
A(e^n)=(0,\min(nt,1)),\qquad V_n=V=0.
\tag{198.2}
$$

All these normalized matrices lie in the same box $[0,2]^4$. Let $R_t$ be the closure of their positive-length orbit and $R_{t,N}$ its truncation through length $N$. For $t>0$,

$$
d_H(R_t,R_0)=2,\qquad
d_H(R_t,R_{t,N})=\max(0,2-Nt).
\tag{198.3}
$$

The corresponding normalized free-row orbit jumps by distance one at $t=0$ and has truncation error $\max(0,1-Nt)$.

*Proof.* Write $B_s=\begin{pmatrix}0&1\\1&s\end{pmatrix}$ for $0\le s\le2$. Direct min-plus multiplication gives $B_s\otimes M_t=B_{\min(2,s+t)}$, proving the product formula. Minimizing each column gives the row formula. Nonnegative payoffs and Bob's constant state-zero walk give $F(e^n)=0$. For $t>0$ the orbit reaches $B_2$ at time $\lceil2/t\rceil$ and is thereafter fixed; for $t=0$ it is the singleton $\{B_0\}$. Since $\|B_s-B_{s'}\|_\infty=|s-s'|$, the Hausdorff formulas follow, and the row calculation is identical with cap one. $\square$

There is therefore no finite truncation modulus depending only on these fixed graphs, their primitive exponents, payoff bound one and coordinate bound two: for any proposed horizon $N\ge1$, the rational input $t=1/(4N)$ has error $7/4$. If $t=2^{-B}$, a matrix error at most $\varepsilon<2$ requires

$$
N\ge\left\lceil(2-\varepsilon)2^B\right\rceil.
\tag{198.4}
$$

This is an exponential lower bound for prefix enumeration in an input of binary length $O(B)$, not a lower bound for all symbolic algorithms. Each specified orbit here is explicitly soluble. With one legal word at every horizon that word is automatically non-improvable; moreover $V_n=0$, so the paper's localization and min-normalization coincide. These are actual localized non-improvable matrices.

Equation (198.3) also proves discontinuity of the orbit-closure operator at zero in the ordinary real parameter metric. Consequently there is no continuous computation of this compact-set output from arbitrary real payoff oracles in the usual Hausdorff representation. Finite-precision answers at the zero oracle are compatible with sufficiently small positive $t$, while the two closures remain distance two apart. This statement concerns real-oracle input and does not establish noncomputability from exact rational or quadratic-field codes.

### 198.3. Fixed-input failures of outer saturation and deterministic rounding

**Proposition 198.2 (Saturated local-error reachability need not converge).** Fix the integer game $N=M_0$ from Proposition 198.1, and put $\Phi(X)=(X\otimes N)^0$, where the superscript denotes min-normalization. Its true matrix orbit after the first edge is $\{N\}$. For every $\delta>0$ there is a finite $\delta$-pseudoorbit from $N$ to the zero matrix, at distance one from that true class, within $[0,1]^4$.

*Proof.* For $0\le c\le1$, the matrix $J_c=\begin{pmatrix}0&c\\c&0\end{pmatrix}$ satisfies $\Phi(J_c)=J_c$. Choose $k$ with $1/k\le\delta$ and set $X_j=J_{1-j/k}$ for $0\le j\le k$. Then $X_0=N$, $X_k=J_0$, and $\|X_{j+1}-\Phi(X_j)\|_\infty=1/k$. At $\delta=1/k$ all these states are exact mesh nodes. $\square$

Thus an outer mesh graph containing every edge $X\to Y$ with $\|Y-\Phi(X)\|_\infty\le\delta$, saturated over all times from $N$, has Hausdorff error at least one at every mesh $1/k$. The row version is $x\mapsto\operatorname{clip}(x,[-1,1])$ for $x=A_1-A_0$: the true free-start row stays zero, while arbitrarily small local errors can traverse its interval of fixed points. The obstruction is to unbounded-time shadowing, not to finite-time error estimates or exact invariant certificates.

The deterministic score quantizer is more restrictive than that outer graph, but it too can fail geometrically on one fixed exact input. At each edge, for a normalized row $z$ set

$$
y=F_e(z),\qquad m=\min_j y_j,\qquad
Q_h(e,z)_j=h\left\lfloor\frac{y_j-m}{h}\right\rfloor.
\tag{198.5}
$$

The exact minimum $m$ is retained as a scalar edge weight. This is rounding of normalized coordinates after each physical update; it is distinct from the payoff-table rounding of Theorem 116.1.

**Proposition 198.3 (A persistent spurious interval for the deterministic score quantizer).** Let $c=1/2$ and $a=(\sqrt2-1)/2$, with complete two-state Bob. Alice has exactly $P:A\to A$, $X:A\to B$, $Y:B\to A$, whose adjacency matrix $\begin{pmatrix}1&1\\1&0\end{pmatrix}$ has positive square. Use

$$
M_P=\begin{pmatrix}0&c\\0&c\end{pmatrix},\qquad
M_X=\begin{pmatrix}0&1\\a&a\end{pmatrix},\qquad
M_Y=\begin{pmatrix}0&1\\-a&-a\end{pmatrix}.
\tag{198.6}
$$

With literal zero rows at every free Alice start, the exact $A$-mode reachable normalized rows have coordinates $R_A=\{0,c\}$, writing the row as $(0,x)$. For the deterministic quantizer (198.5), at $h=2^{-n}$, $n\ge1$, their reachable counterparts have coordinates

$$
R_{A,h}=\{jh:0\le j\le c/h\},\qquad
d_H(R_{A,2^{-n}},R_A)=\tfrac14\quad(n\ge2).
\tag{198.7}
$$

*Proof.* The difference map for $\begin{pmatrix}0&1\\d&d\end{pmatrix}$ is $x\mapsto\operatorname{clip}(x+d,[0,1])$, since its two output columns are $\min(0,x+d)$ and $\min(1,x+d)$. The edge $P$ resets to $c$. Every return at $A$ is either $P$ or $XY$. On $x=0,c$, the two translations of $XY$ cancel without clipping because $c+a<1$. A free start at $B$ followed by $Y$ also gives coordinate zero at $A$. Both coordinates are attained by positive words, and there are no others.

For a dyadic mesh write $a=kh+r$, where $k\ge0$ and $0<r<h$; irrationality ensures the latter inequalities. If $x$ is a mesh coordinate in $[0,c]$, rounding after $X$ gives $x+kh$. If $x\ge h$, the subsequent $Y$ gives unrounded difference $x-r$, whose floor is $x-h$. At $x=0$ the difference clips to zero. The rounded $XY$ return is therefore exactly $x\mapsto\max(x-h,0)$. The reset $P$ sets $c$, so its successive returns visit every stated mesh point; the free $B$ start adds only zero. For $n\ge2$, the coordinate $1/4$ occurs and has distance $1/4$ from $\{0,1/2\}$; no point of that interval is farther from its endpoints. $\square$

The exact reachable class is finite at each mode. Nevertheless vanishing local errors in this specific deterministic scalar-certification graph do not approximate its geometry. Bias accumulates along the neutral physical return $XY$. The same construction works with rational $a=1/3$ on every dyadic mesh, so the phenomenon does not assert a newly difficult rational exact-value class. It refutes geometric completeness of this quantizer, while allowing stronger exact invariant descriptions.

### 198.4. Recurrent slacks alone supply no suffix-uniform rate

**Proposition 198.4 (Fixed game, prefix and recurrent matrix, arbitrarily delayed attraction).** Take one-vertex Alice with loops $P,N,R$, complete two-state Bob, and

$$
M_P=\begin{pmatrix}0&1\\0&1\end{pmatrix},\qquad
M_N=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
M_R=\begin{pmatrix}0&0\\0&0\end{pmatrix}.
\tag{198.8}
$$

The actual free-start prefix $P$ produces $A(0)=(0,1)$. Fix $C(0)=0$, identity tight assignments, and, for each integer $T\ge0$, the whole legal suffix $N^TRRR\cdots$. The reference remains $C(n)=0$, all slacks are nonnegative, and their entrywise infimum and liminf are the same fixed matrix $\Delta=0$. Its zero graph is strongly connected. Nevertheless

$$
A(n)-C(n)=
\begin{cases}
(0,1),&0\le n\le T,\\
(0,0),&n\ge T+1.
\end{cases}
\tag{198.9}
$$

*Proof.* The matrix $N$ fixes $(0,1)$, whereas $R$ sends it to zero. Both fix the reference zero row with tight diagonal candidates. Off-diagonal slacks equal one during $N$ and zero at every $R$, which verifies the all-time lower bound and recurrent-infimum hypotheses of §§196–197. Their shortest-path limit is zero, and the literal updates give (198.9). $\square$

For any claimed convergence time based only on this fixed game, prefix row, $\Delta$ and centered accuracy less than $1/2$, choose $T$ at least that time. The centered error is still $(-1/2,1/2)$. Thus there is no rate uniform over all such legal suffixes, even though every suffix here is eventually constant and computable. The window regulator $N(\varepsilon)$ in Lemma 197.9 is additional information.

A global tight cap does not repair the missing rate. Replace $M_P$ by $M_P-\tfrac12\mathbf1$. Every physical matrix then has designated diagonal sum zero, so its candidate inequalities make the coordinate mean nonincreasing on every word. The words $N^n$ attain zero, giving the original value $V=0$. The prefix row is now $(-1/2,1/2)$, stays there for $T$ suffix steps, and becomes $(-1/2,-1/2)$ at the first $R$. The reference, recurrent matrix and centered error through time $T$ are unchanged.

### 198.5. What the score quantizer still certifies, and what was already prior

**Lemma 198.5 (Supporting scalar error and state bound for (198.5)).** Let $G,H$ be arbitrary finite primitive physical directed multigraphs, $d=|V_G|$, and let $b\ge1$ make Bob's Boolean adjacency power positive. Write $p_-,p_+$ for the least and greatest actual physical edge-pair payoffs and $\Omega=p_+-p_-$. For $h\in K$, $h>0$, the reachable graph of (198.5), initialized at $(v,0)$ for every Alice vertex $v$, is finite. If $r_h$ is its maximum reachable cycle mean, then

$$
r_h\le V\le r_h+h,
\qquad
|\mathcal S_h|\le |V_H|\,d\bigl(\lfloor b\Omega/h+b\rfloor+1\bigr)^{d-1}.
\tag{198.10}
$$

It has at most $d\bigl(\lfloor b\Omega/h+b\rfloor+1\bigr)^{d-1}|E_H|$ edges, retaining every parallel physical Alice label. A reachable cycle and a finite potential certify the two scalar endpoints. These conclusions validate the particular quantizer in Proposition 198.3; they do not assert a new general approximation theorem or improve the earlier sparse state bound.

*Proof.* Along a fixed whole legal word let $z_t$ be the quantized normalized row, $s_t$ the sum of its recorded minima, and $B_t=s_t\mathbf1+z_t$. Flooring, monotonicity and additive homogeneity give

$$
F_{e_{t+1}}(B_t)-h\mathbf1\le B_{t+1}\le F_{e_{t+1}}(B_t),
\qquad B_t\le A_t\le B_t+th\mathbf1.
$$

Since $\min z_t=0$, this implies $s_t\le F(w[1:t])\le s_t+th$ for every word and every prefix.

For any finite starting row $U$ and any $b$ actual Alice edges, unrounded evolution has each coordinate between $\min U+bp_-$ and $\min U+bp_+$. The upper bound uses an actual length-$b$ Bob path from a minimizing coordinate of $U$ to each terminal vertex. Compare the rounded and unrounded evolutions over only their last $b$ steps, from the same rounded starting row. Their coordinate discrepancies lie between $-bh$ and zero, so rounded spread is at most $b\Omega+bh$. At $t<b$, backwards Bob paths into every terminal vertex and the literal zero start give spread at most $t\Omega+th$. Thus every reachable $z$ has coordinates $k_jh$ with $\min k_j=0$ and $0\le k_j\le\lfloor b\Omega/h+b\rfloor$. Choosing a zero coordinate proves the row count. Every physical outgoing Alice edge gives one deterministic transition, proving the edge count. Missing Bob transitions remain infinite throughout.

Subtract $r_h$ from every reachable graph edge weight $m$. Every cycle has nonpositive reduced weight. The maximum reduced weight of a finite path starting at $s$, including the empty path, defines a finite $H(s)\in K$: deleting nonpositive cycles leaves a simple path. Every transition $s\to s'$ satisfies

$$
m\le r_h+H(s)-H(s').
\tag{198.11}
$$

Telescoping and the wordwise bound yield $F(w)\le |w|(r_h+h)+\operatorname{osc}H$, hence the upper endpoint. Follow a physical access path to an attaining graph cycle and repeat its physical labels. The rounded scalar has rate $r_h$ at every horizon, including terminal fragments, and the true offline payoff is at least that scalar. This proves the lower endpoint without restarting Bob between cycles. $\square$

At $h=\varepsilon\Omega$, $\Omega>0$, the state bound in (198.10) is $|V_H|d(\lfloor b/\varepsilon+b\rfloor+1)^{d-1}$. If $\Omega=0$, the value is exactly the common payoff. For decreasing $h_n=\Omega2^{-n}$, taking running maxima of $r_{h_n}$ and running minima of $r_{h_n}+h_n$ gives nested scalar intervals of width at most $\Omega2^{-n}$. This says nothing about Hausdorff convergence of their normalized state sets; Proposition 198.3 disproves that implication for this very quantizer.

The sharper antecedent is Theorem 116.1: retaining exact per-Alice-edge baselines and rounding only the within-edge variation $W$ gives

$$
|V_H|\,d\bigl(1+b\lfloor W/h\rfloor\bigr)^{d-1},\qquad W\le\Omega.
\tag{198.12}
$$

Proposition 117.1 already gives its Bellman upper potential and physical periodic lower witness, and Corollary 119.1 already proves polynomial bit time in the input length and $1+W/h$ for fixed $d$. Its bound is no larger than (198.10). Section 194 independently supplies arbitrary-primitive physical splicing, effective pressure enclosures and periodic whole-word certificates. The new use of the score quantizer here is its explicit geometric counterexample, together with a direct check that scalar certification survives that failure. Cycle-mean computation itself is standard: R. M. Karp, *A characterization of the minimum cycle mean in a digraph*, Discrete Mathematics 23 (1978), 309–311, [DOI 10.1016/0012-365X(78)90011-0](https://doi.org/10.1016/0012-365X(78)90011-0).

For comparison, on fixed physical graphs $\|P-P'\|_\infty\le\eta$ gives $|F_P(w)-F_{P'}(w)|\le |w|\eta$ and therefore $|V(P)-V(P')|\le\eta$. Scalar value is Lipschitz even though the true orbit closure in Proposition 198.1 is discontinuous.

### 198.6. Physical replay fixtures, source checks and remaining scope

The supplied exact replay uses rational pairs $a+b\sqrt2$, sign comparisons by squares, and actual infinite entries for absent Bob transitions. Its rotation fixture has one-vertex Alice with two loops, complete two-state Bob, $\theta=\sqrt2-1$, and matrices

$$
M_\delta=\begin{pmatrix}-\delta/2&1-\delta/2\\\delta/2&\delta/2\end{pmatrix},
\qquad \delta\in\{\theta,\theta-1\}.
\tag{198.13}
$$

The difference update is $x\mapsto\operatorname{clip}(x+\delta,[0,1])$. Choosing the two increments to maintain $x_n=\{n\theta\}$ gives a whole predetermined Alice word with zero coordinate mean and bounded endpoint row. The diagonal candidate sum is zero on either edge, so the mean never increases on any word. Hence its independently known value is zero; this fixture is a sanity check, not a new exact-value class.

The genuinely sparse fixture has Bob support $0\to0,0\to1,1\to2,2\to0$, with primitive exponent four, and Alice edges $A\to A$, $A\to B$, $B\to A$. In that order its literal matrices are

$$
\begin{pmatrix}\sqrt2-1&1/3&+\infty\\+\infty&+\infty&1+\sqrt2\\-2&+\infty&+\infty\end{pmatrix},\quad
\begin{pmatrix}2/3&1-\sqrt2&+\infty\\+\infty&+\infty&-1\\\sqrt2&+\infty&+\infty\end{pmatrix},\quad
\begin{pmatrix}-1&2&+\infty\\+\infty&+\infty&1-\sqrt2\\1/2&+\infty&+\infty\end{pmatrix}.
\tag{198.14}
$$

It exercises the last-$b$-step bound without completing Bob's graph or changing physical time. The observed certificate sizes are:

| Physical fixture | Relative mesh $\varepsilon=h/\Omega$ | Reachable states | Bound (198.10) | Edges |
| --- | --- | --- | --- | --- |
| Rotation | $1/2$ | 1 | 8 | 2 |
| Rotation | $1/4$ | 3 | 12 | 6 |
| Rotation | $1/8$ | 6 | 20 | 12 |
| Rotation | $1/16$ | 6 | 36 | 12 |
| Sparse | $1/2$ | 6 | 1,014 | 11 |
| Sparse | $1/4$ | 14 | 2,646 | 24 |

The retained `replay-result.json` reports 400 product/free-row horizons, 27 height/rate cases, 417 neutral pseudoorbit steps, 511 two-edge returns on nine dyadic meshes for Proposition 198.3, six delayed suffixes, and all six rounded graph certificates. Across those certificates it checks 356 whole Alice words through horizon five, 920 whole lawful Bob walks in endpoint enumerations through horizon three, all 67 potential inequalities, and an attaining cycle for each graph. A further 81 two-vertex cases compare the cycle-mean formula with direct simple-cycle enumeration. Counts include repeated checks across meshes.

For this draft, the supplied replay was rerun in memory with only its two artifact writes and final print omitted. It exited zero, reproduced the supplied result exactly, and reproduced all six stored graphs, potentials and attaining cycles after JSON serialization. This is a rerun of the supplied implementation, not a claim of an independently implemented checker. The independent mathematical review traced the propositions to their literal physical matrices and compared the new claims with the fixed-pin antecedents. Finite replay corroborates arithmetic; the displayed proofs supply the universal and infinite-time statements. No Lean verification or repository build is claimed.

Retained source checks dated 2026-12-10 include the arXiv abstract/history, author query and topic query. They show only v1 of `2603.21449` (22 March 2026), alongside *Non-alternating mean payoff games*, `2505.02183v2` (18 May 2025). The retained OpenAlex record `W7140158823`, updated 24 November 2026, reports zero citations, and its citing-work query has zero results. These successful checks found no newer solution; they are not an exhaustive literature search. The originating proof reports unusable Google and DuckDuckGo responses, Semantic Scholar HTTP 429, and unrelated Bing results; those are not evidence of absence. This draft reviews retained responses rather than claim a new live literature sweep.

The arguments are `repo-derived` ordinary mathematical deductions from the supplied `q61/proof.txt`, `replay.py`, `replay-result.json` and `rounded-certificates.json`, with the primary TeX and retained metadata above. The original paper owns the offline game and integer finiteness theorem. Base §§2,8,22, Continuation II §§116–120, Continuation III §183, and this volume §§194,196–197 retain their prior attribution. In particular, the coarse orbit-modulus, fixed-input rounding and suffix-rate obstructions are distinct from base §22's exact-output theorem; the scalar conclusions are already prior.

The unresolved geometric question is whether some stronger representation approximates exact $K$-coded true reachable closures with a modulus depending on the full input while preserving all actual words and closed boundaries. Propositions 198.1–198.4 neither establish nor refute that general possibility. Shrinking intervals in $K$ do not force their real limit to lie in $K$, and at equality they need not terminate a closed comparison. Base Theorem 22.1 continues to govern unrestricted exact output with decidable zero comparison; unrestricted field membership remains open. No solution of Question 6.2, unrestricted occupation classification, or completeness theorem for finite invariant certificates is asserted.

## 追加锚（本行以下为增补区）

## 199. An exact negative subcap in the coupled three-score game

This section follows §198 at Theory revision `03b5e9aff59a1a5c2d245633fff454dd263a74a2`. Put $K=\mathbb Q(\sqrt2)$ in its positive embedding and

$$
\theta=\sqrt2-1,\qquad q=1-\theta,\qquad r=\theta/2,
\qquad \tau=\frac{2-5\theta}{30}=\frac{7-5\sqrt2}{30}<0.
\tag{199.1}
$$

The physical coupled core is **already** Definition 3.1 of the base volume. Its Theorem 3.2 proves strict negative value for negative margin, with a near-cap loss bracket; it does not give the exact value below. The additional ingredient here is a sorted **full-score-row** dominance argument for the symmetric core at $h=-r$. It bounds optimization over both axes by a boundary comparison and then uses the existing closed first-reset method. The comparison does not replace the actual two-coordinate wordwise state by a one-register observer.

**Theorem 199.1 (Exact coupled negative-margin subcap).** The eleven-edge primitive physical game in §199.1 has computed assignment cap $0$, actual projective reachable closure exactly $[0,1]^2$ at Alice vertex $A$, and original offline value

$$
V=\tau.
\tag{199.2}
$$

For each separately prescribed pair of initial vertices, and also with either or both starts free, let $H_n$ be the largest free-terminal offline payoff at physical horizon $n$. Then

$$
n\tau-30\le H_n\le n\tau+12\qquad(n\ge1).
\tag{199.3}
$$

One actual eventually periodic Alice word attains the limiting rate, with an actually reached eigenrow after $21$ edges from $(A,0)$. In particular, for every supplied $z\in K$,

$$
V\ge z\quad\Longleftrightarrow\quad \tau\ge z,
\tag{199.4}
$$

including exact threshold equality $z=\tau$, strictly below the assignment cap. The unchanged six-edge game of base Definition 3.1 also has $V(-\theta/2)=\tau$ with its original loop cost $-1$.

### 199.1. Every physical edge, its duration and the original offline semantics

Bob has vertices $0,1,2$ and all nine directed transitions, including loops. Rows below are Bob sources and columns are Bob targets. For $h\in K$ define the following **literal physical matrices**:

$$
M_X^h(+)=
\begin{pmatrix}
-\theta/3&1-\theta/3&1-\theta/3\\
-\theta/3&2\theta/3&1-\theta/3\\
-\theta/3&h+2\theta/3&-\theta/3
\end{pmatrix},\qquad
M_X^h(-)=
\begin{pmatrix}
q/3&1-2q/3&1+q/3\\
-2q/3&-2q/3&1+q/3\\
q/3&h-2q/3&q/3
\end{pmatrix}.
\tag{199.5}
$$

The signs stand for the two original increments $\theta,-q$. Obtain $M_Y^h(\pm)$ by exchanging indices $1,2$ in **both** rows and columns. Set

$$
M_R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},
\qquad M_L(i,j)=-1.
\tag{199.6}
$$

Alice has exactly these eleven physical edges on $A,B$:

| Physical labels | Source and target | Cost matrix | Number of edges | Duration per edge |
| --- | --- | --- | ---: | ---: |
| $X_+,X_-,Y_+,Y_-$ | $A\to B$ | $M_X^{-r}(\pm),M_Y^{-r}(\pm)$ | 4 | 1 |
| $U_{X,+},U_{X,-},U_{Y,+},U_{Y,-}$ | $A\to B$ | $M_X^1(\pm)-10,M_Y^1(\pm)-10$ | 4 | 1 |
| $U_I$ | $A\to B$ | $M_R-10$ | 1 | 1 |
| $R$ | $B\to A$ | $M_R$ | 1 | 1 |
| $L$ | $A\to A$ | $M_L$ | 1 | 1 |

The subtraction is from **every entry**. These formulas specify all $99$ payoffs in $\tfrac16\mathbb Z[\sqrt2]$, within $[-12,2]$. In contrast to §195's duration-one preparation loops, the present preparation edge must be followed by the actual return $R$ to reach $A$ again. Alice's multiplicity adjacency and its square are

$$
\begin{pmatrix}1&9\\1&0\end{pmatrix},\qquad
\begin{pmatrix}10&9\\1&9\end{pmatrix}>0.
\tag{199.7}
$$

Bob's adjacency is already positive. Thus both original graphs are primitive; no Bob edge is deleted.

For prescribed start $(A,0)$ initialize exactly

$$
S(\varepsilon)=(0,+\infty,+\infty),\qquad
S(we)_j=\min_i\{S(w)_i+M_e(i,j)\},\qquad W(w)=\min_jS(w)_j.
\tag{199.8}
$$

Induction by the last Bob edge identifies $S(w)_j$ with the minimum over **whole legal responding walks** from $0$ to $j$. Alice chooses the entire physical word before this minimum. Free Bob start instead uses $(0,0,0)$; a different prescribed start puts the single zero at that vertex. Terminal vertices remain free throughout. Returns, preparation boundaries and certificate boundaries never restart Bob.

This is the displayed finite-game definition preceding equation (6) in Meyerovitch–Young v1. Its preceding prose mistakenly puts Bob's walk in $H$; the displayed formula, consistently with the payoff domain, puts him in $G$. The displayed formula is used here. [Original game](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6)

The minimum assignment means are:

| Edge type | Minimum assignment mean | Number of minimizing permutations |
| --- | ---: | ---: |
| Each critical $X_\pm,Y_\pm$ | $0$ | $1$ |
| $R$ | $0$ | $1$ |
| Each of the five preparations | $-10$ | $1$ |
| $L$ | $-1$ | $6$ |

For a critical matrix, remove the column shifts, whose sum is zero. With $a=\max(0,-\delta)$ and $b=\min(1,1-\delta)$, the five nonidentity permutation sums are $b-a,1,1-r,b+1,1-r-a$. They are positive for both $\delta=\theta,-q$, since $0<r<\theta$. The return and preparations are checked in the same way. Every assignment weight is nonpositive, and a critical edge followed by $R$ has assignment mean zero. Hence the computed maximum assignment-cycle mean is exactly $0$. It is only a cap; (199.2) is a strict subcap value.

Every finite row is sent by $R$ to a row with zeroth coordinate its minimum and other coordinates within one of it. Indeed $F_R(S)_0=\min S$, and column $j=1,2$ has all entries in $[0,1]$. The loop $L$ sends it to $(\min S-1)\mathbf1$. Consequently every positive physical prefix ending at $A$ has row

$$
s_0\mathbf1+(0,x,y),\qquad (x,y)\in[0,1]^2.
\tag{199.9}
$$

We group an $A\to B$ edge and its required $R$ only for bookkeeping. Such a pair has physical duration **two**; $L$ still has duration one.

### 199.2. Actual pair maps and sorted full-row dominance

For an input (199.9), write a critical $X$ pair's output as $(s_0+g)\mathbf1+(0,x',y')$. Direct minima of (199.5)–(199.6) give

| Pair | Scalar increment $g$ | $x'$ | $y'$ |
| --- | --- | --- | --- |
| $X_+R$ | $-\theta/3$ | $\min(x+\theta,1,y+\theta-r)$ | $y$ |
| $X_-R$ | $q/3-a$, where $u=\min(x,y-r)$ and $a=(q-u)_+$ | $(u-q)_+$ | $\min(1,y+a)$ |

For $Y$ exchange $x,y$. These are the full lossy maps on the **entire closed square**, including all cuts and ties. Guards do not restrict Alice's legality.

For example, before the return, after removing $s_0-\theta/3$, the plus row is $(0,\min(q,x,y-r)+\theta,y)$. Its middle coordinate lies in $[0,1]$ because $r<\theta$, so $R$ fixes it. For minus, after removing $s_0+q/3$, the row is $(\min(0,x-q),u-q,y)$. The return's zeroth coordinate is $\min(0,u-q)=-a$, its first is $u-q$, and its normalized second is $\min(1,y+a)$. This proves the table from all three predecessors.

**Lemma 199.2 (Sorted full-row dominance).** If $0\le x\le y\le1$, then for either fixed sign, advancing $x$ gives a componentwise larger **full output row** than advancing $y$, after sorting only output coordinates $1,2$ in each row. The scalar score is retained in this comparison.

*Proof.* For plus both gains equal $-\theta/3$. Put

$$
A=\min(x+\theta,1,y+\theta-r),\qquad
B=\min(y+\theta,1,x+\theta-r).
$$

The sorted normalized pairs are $(\min(A,y),\max(A,y))$ and $(x,B)$, since $B\ge x$. Both $A,y$ are at least $x$. If $B\le y$ the larger-coordinate comparison follows; otherwise $B$ is at most each of $x+\theta,1,y+\theta-r$, so $B\le A$.

For minus put $u=\min(x,y-r)$, $v=x-r=\min(y,x-r)$, $a=(q-u)_+$ and $b=(q-v)_+$. Then

$$
u\ge v,\qquad u-v=\min(r,y-x),\qquad
0\le b-a\le u-v\le y-x.
$$

The gains obey $q/3-a\ge q/3-b$. The respective sorted normalized pairs are

$$
\bigl((u-q)_+,\min(1,y+a)\bigr),\qquad
\bigl((v-q)_+,\min(1,x+b)\bigr).
$$

They are ordered componentwise because $u\ge v$ and $y+a\ge x+b$. They are already sorted: the active component is at most $x$ in both cases and the parked component is at least its previous value. Adding the ordered gains proves the full-row assertion. All inequalities are weak. $\square$

For $k$ remaining critical pairs, the optimum terminal minimum $B_k(S)$ is monotone in the raw row, commutes with common scalar shifts, and is symmetric under exchanging coordinates $1,2$. The symmetry exchanges physical $X,Y$ choices and preserves $R$. Lemma 199.2 and finite-horizon backward induction therefore allow an optimal choice to advance a smaller coordinate at each pair, for either chosen sign. This compares Alice's whole-word optima; it makes no online choice of a Bob path.

Sorting the input as $(0,m,M)$, $m\le M$, and raising $M$ to $1$ can only raise $B_k$. From $(0,m,1)$, smaller-coordinate choices keep the parked coordinate exactly $1$; choose $X$ at a tie. Thus the one-dimensional boundary below is an exact upper comparison for every actual core block, including arbitrarily many axis switches. Conversely every fixed boundary word can be run from an actual finite row with only bounded discrepancy: monotonicity and common additive equivariance imply $\|F_w(S)-F_w(T)\|_\infty\le\|S-T\|_\infty$ for every physical word. Literal reachability of the comparison boundary is not assumed.

### 199.3. Closed reset certificate and the exact twelve-arc table

On the comparison row $(0,x,1)$ the scalar maps are

$$
\begin{array}{c|c|c|c}
 &f(x)&g(x)&\text{closed uncut input}\ \hline
+&\min(x+\theta,1)&-\theta/3&[0,q]\\
-&\max(0,\min(x,1-r)-q)&q/3-(q-x)_+&[q,1-r].
\end{array}
\tag{199.10}
$$

An uncut step translates by $\theta$ or $-q$. Strict cuts output exactly the three seeds $0,1,s$, where $s=\theta-r=r$: plus above $q$ outputs $1$; minus below $q$ outputs $0$; minus above $1-r$ outputs $s$. A contact is uncut. In particular both signs are retained at $q$, and minus is uncut at $1-r$.

Here is the complete **all-real-start closed** uncut certificate. Starting with $([0,1],d=0)$, a guard $[a,b]$ and jump $j$ replace a surviving initial interval $[l,u]$ by $[\max(l,a-d),\min(u,b-d)]$, keeping it exactly when the lower endpoint is at most the upper, and replace displacement $d$ by $d+j$. Put $\rho=\sqrt2$ for the table.

| Depth | Uncut word | Closed initial interval | Current displacement |
| ---: | --- | --- | --- |
| 1 | $+$ | $[0,2-\rho]$ | $\theta$ |
| 1 | $-$ | $[2-\rho,(3-\rho)/2]$ | $\theta-1$ |
| 2 | $++$ | $[0,3-2\rho]$ | $2\theta$ |
| 2 | $+-$ | $[3-2\rho,(5-3\rho)/2]$ | $2\theta-1$ |
| 2 | $-+$ | $[2-\rho,(3-\rho)/2]$ | $2\theta-1$ |
| 3 | $+-+$ | $[3-2\rho,(5-3\rho)/2]$ | $3\theta-1$ |
| 3 | $-++$ | $[2-\rho,5-3\rho]$ | $3\theta-1$ |
| 3 | $-+-$ | $[5-3\rho,(3-\rho)/2]$ | $3\theta-2$ |
| 4 | $+-++$ | $[3-2\rho,6-4\rho]$ | $4\theta-1$ |
| 4 | $+-+-$ | $[6-4\rho,(5-3\rho)/2]$ | $4\theta-2$ |
| 4 | $-+-+$ | $[5-3\rho,(3-\rho)/2]$ | $4\theta-2$ |
| 5 | $+-+-+$ | $[6-4\rho,(5-3\rho)/2]$ | $5\theta-2$ |
| 5 | $-+-++$ | $[5-3\rho,(3-\rho)/2]$ | $5\theta-2$ |
| 6 | $+-+-++$ | $[6-4\rho,(5-3\rho)/2]$ | $6\theta-2$ |
| 7 | none | empty | — |

The survivor counts are $2,3,3,3,2,1,0$. At depth six even the smallest current phase equals $(6-4\rho)+(6\theta-2)=2\theta>1-r$, above both uncut guards. Thus every seven-pair word has a strict cut, uniformly over all real initial phases, including singleton candidates. An initial first-reset piece has at most seven pairs; an uncut final tail has at most six.

Enumerating an uncut prefix from each seed followed by its **first strict cut** gives exactly the following twelve arcs. A sign word denotes its literal sequence of $X_\pm R$ pairs, with physical duration $d=2|w|$. Let $h(0)=0$, $h(1)=1/5$, $h(s)=0$.

| Source | Target | Sign word | Physical duration $d$ | Actual scalar gain $G$ | $\tau d+h(\mathrm{source})-h(\mathrm{target})-G$ |
| --- | --- | --- | ---: | --- | --- |
| $0$ | $0$ | $-$ | 2 | $(2\theta-2)/3$ | $9/5-\rho$ |
| $0$ | $0$ | $+-$ | 4 | $(4\theta-2)/3$ | $44/15-2\rho$ |
| $0$ | $1$ | $+++$ | 6 | $-\theta$ | $1/5$ |
| $0$ | $s$ | $++-$ | 6 | $(1-3\theta)/3$ | $1/15$ |
| $1$ | $1$ | $+$ | 2 | $-\theta/3$ | $2/15$ |
| $1$ | $s$ | $-$ | 2 | $(1-\theta)/3$ | $0$ |
| $s$ | $0$ | $-$ | 2 | $(7\theta-4)/6$ | $23/10-3\rho/2$ |
| $s$ | $1$ | $++$ | 4 | $-2\theta/3$ | $1/15$ |
| $s$ | $0$ | $+--$ | 6 | $(15\theta-8)/6$ | $157/30-7\rho/2$ |
| $s$ | $0$ | $+-+-$ | 8 | $(19\theta-8)/6$ | $191/30-9\rho/2$ |
| $s$ | $1$ | $+-+++$ | 10 | $(1-5\theta)/3$ | $2/15$ |
| $s$ | $s$ | $+-++-$ | 10 | $(2-5\theta)/3$ | $0$ |

All displayed slacks are nonnegative by exact order in $K$. Telescoping their potential bounds every reset cycle rate by $\tau$, and the last loop attains $\tau$. This proves the maximum rate exactly without a numerical optimizer.

Every finite boundary word splits into an initial piece through its first reset, complete seed arcs, and a final uncut tail. Each pair gain is at most $q/3<1/5$, and $-1/100<\tau<0$. The two incomplete pieces contain at most thirteen pairs altogether. The potential oscillation is $1/5$. Thus at $k$ pairs its scalar gain is at most

$$
2k\tau+13(1/5-2\tau)+1/5<2k\tau+4.
\tag{199.11}
$$

With no reset, $k\le6$ and the same bound holds directly. Lemma 199.2 transfers (199.11) to **every** actual pure-core word from every square input, with all four sign/axis choices available.

### 199.4. Every preparation, every loop, all starts and free terminal endpoints

For a square input $S=s_0\mathbf1+(0,x,y)$, every unshifted preparation entry is at most $2$. Its actual fee-$10$ edge and return therefore end in the square, with scalar at most $s_0-8$ and **every output coordinate** at most $s_0-7$. On the other hand, $X_-R$ has every coordinate at least

$$
s_0-2q/3-r>s_0-1.
$$

Consequently this critical pair dominates each preparation pair componentwise by at least $6$. It dominates the actual loop output $(s_0-1)\mathbf1$ by at least

$$
c=1-2q/3-r=1/3+\theta/6>1/3.
\tag{199.12}
$$

Consider any physical word beginning and ending at $A$ from a finite square row. Replace every preparation pair by $X_-R$, and each loop $L$ by $X_-R$. Monotonicity and common additive equivariance propagate the row inequalities through all later edges. For $b$ loops and $p$ preparation pairs, the resulting legal pure-core word has physical length $n+b$ and endpoint row at least the old row plus $(cb+6p)\mathbf1$. Its input is unchanged. Applying (199.11) gives the original gain bound

$$
\tau(n+b)+4-cb-6p\le\tau n+4.
\tag{199.13}
$$

This accounts for the extra edge replacing each duration-one loop, and for all preparation fees. It applies regardless of the number of preparations, loops, sign changes or axis switches. No Bob minimum is restarted.

For any prescribed Bob start, the first complete pair from $A$ has finite row, scalar at most $2$, and square normalized phase. If the first letter is $L$, its row is exactly $-\mathbf1$. From Alice start $B$, the forced initial $R$ has scalar zero and ends in the square for each Bob start. A final unmatched $A\to B$ edge increases the free-terminal minimum by at most $2$, since all its entries are at most $2$. There is at most one such final edge. Combining these bounded pieces with (199.13), and checking the one-edge horizons directly, yields $H_n\le n\tau+12$. This is uniform over prescribed starts; taking a union of Alice starts or a minimum over Bob starts gives the same upper bound for the corresponding free starts.

The same argument without the five preparations proves the six-edge upper bound for the unchanged base game, rather than for a relabelled scalar surrogate.

### 199.5. Whole Bob paths, the attaining period and an actual eigenrow

Let $C=(0,s,1)$ be a finite **comparison** row at $A$. The physical ten-edge period

$$
P=X_+R\,X_-R\,X_+R\,X_+R\,X_-R
\tag{199.14}
$$

satisfies

$$
F_P(C)=C+10\tau\mathbf1.
\tag{199.15}
$$

Its active phases, including both ends, are $\theta/2,3\theta/2,5\theta/2-1,7\theta/2-1,9\theta/2-1,\theta/2$. The first four pairs are uncut. The final minus makes a **strict coupling cut**, whose loss is retained.

Write $B_P(i,j)$ for the least cost of an entire Bob walk from $i$ to $j$ over $P$. Equation (199.15) implies, for every $i,j$,

$$
B_P(i,j)\ge10\tau+C_j-C_i.
\tag{199.16}
$$

Every whole responding Bob walk, not just a selected response, obeys this inequality, and period endpoints telescope under concatenation. The legal Bob path staying at state $0$ costs exactly $10\tau$ per period: its three plus and two minus diagonal contributions sum to $-(3\theta-2q)/3=(2-5\theta)/3$.

From $(A,0)$ use the single predetermined Alice word $LP^\infty$. After its actual $L$ the row is $-\mathbf1\ge C-2\mathbf1$. Therefore monotonicity and additive equivariance imply

$$
\min F_{P^k}(-\mathbf1)\ge10k\tau-2.
$$

Every partial period has at most nine edges, whose costs are at least $-2$. Hence the same word has payoff at least $n\tau-30$ at every horizon $n\ge1$. The actual $L$ produces the same finite row from every Bob start, including free start. From Alice start $B$, take $R$ then $L$; the same argument applies with one extra initial edge, and the short initial horizon has nonnegative payoff. The lower bound in (199.3) follows for every start convention. Together with the upper bound it proves existence of the original limit and (199.2)–(199.4).

Attainment also occurs on an actual row, rather than only by comparison with $C$. Direct physical multiplication gives

$$
D=S(LP^2)=\left(
\frac{-5-5\sqrt2}{6},\ 
\frac{13-17\sqrt2}{6},\ 
\frac{11-10\sqrt2}{3}\right),\qquad
F_P(D)=D+10\tau\mathbf1.
\tag{199.17}
$$

This is time $21$. Its projective phase is $(3-2\sqrt2,(9-5\sqrt2)/2)$, strictly inside the square. For every integer $k\ge2$,

$$
S(LP^k)=D+(k-2)10\tau\mathbf1,\qquad
W(LP^k)=D_0+(k-2)10\tau.
\tag{199.18}
$$

An optimal Bob entry walk ending at $0$, followed by the constant-$0$ path on subsequent periods, realizes these exact minima. Terminal fragments are already controlled above. Since $L$ and $P$ belong to the original six-edge core, they also give its matching lower bound.

### 199.6. The true reachable square and a literal coupled continuation

The boundary reduction above is an optimization comparison. The actual projective state remains two dimensional. After $L$, fix $k\ge0$ and choose independently $0\le a,b\le k$. Use $a$ balanced $U_X$ rotation pairs and $k-a$ copies of $U_IR$, followed by $b$ balanced $U_Y$ rotation pairs and $k-b$ copies of $U_IR$. At phase below $q$ choose plus; otherwise choose minus. All signs are fixed by the prescribed counts, before Bob responds. On these preparation phases the $h=1$ designated diagonals attain the minima, and each return fixes the phase.

Putting $x_j=\{j\theta\}$ and $c(x,y)=(-(x+y),2x-y,2y-x)/3$, the **actual full row**, including every fee, at the common physical time $1+4k$ is

$$
S(w_{kab})=(-1-20k)\mathbf1+c(x_a,x_b).
\tag{199.19}
$$

There are exactly $(k+1)^2$ distinct rows at that time. Irrationality makes the $x_j$ distinct; independent irrational rotation and the ability to choose $k\ge\max(a,b)$ make their union dense in $[0,1]^2$. Equation (199.9) gives the opposite inclusion for all positive prefixes ending at $A$. Thus the true reachable closure at $A$ is **exactly** the square, not a postulated ambient box. From other initial vertices the actual prefix $L$, or $RL$, gives the same dense family up to bounded initial time. A finite exceptional row at time zero is not included in this positive-prefix projective closure.

The parked coordinate also changes an actual continuation payoff. At the same length-five preparation prefixes with phases $(\theta,0)$ and $(\theta,\theta)$, the common physical suffix $X_-R$ has respective residual free-terminal payoffs

$$
-2q/3-r,\qquad -2q/3+r.
\tag{199.20}
$$

Each residual subtracts its own prefix's actual free-terminal payoff, including the fee. Their difference is $\theta$. This is compatible with Lemma 199.2: value dominance does not assert equality of wordwise residuals under a one-coordinate projection.

For a second check of scope, $M_X^{-r}(+)$ has three exhibited nonzero two-by-two mixed-difference magnitudes $q,1,1-r$. All are distinct. Row and column offsets cancel in mixed differences, and independent row/column permutations preserve the collection of all such magnitudes. A common-toll matrix has only $|c|,2|c|$ as possible nonzero magnitudes. These literal matrices are therefore outside that offsets/permutations family. The negative off-diagonal coupling is also outside §193's optional **nonnegative** off-diagonal increments.

### 199.7. Exact replay, attribution and the remaining original problem

The supplied proof and standard-library replay were reviewed against the cached original v1 TeX and the fixed Theory revision above. The TeX's displayed game is at lines 427–435, Question 6.1 at 1213–1215. Its integer-box/pigeonhole arguments at 738–746 and 1105–1117 do not turn a bounded $K$ box into a finite set. The supplied replay was rerun with only its fixed-pin literal updated from `8f3882e78f341127857b37ffde30572b94f546d6` to the revision above; artifact writes were confined to the independent research directory. All twelve present `MEYEROVITCH_YOUNG*.md` files matched their requested-pin blobs byte for byte. No new live literature search is asserted.

An independently written exact checker, importing no supplied checker code, expands (199.5), constructs all physical pair matrices and verifies the small certificates. Both implementations use rational pairs $a+b\sqrt2$ and exact square comparisons for order; floating-point tolerances are not used.

| Exact check | Supplied replay, rerun | Independent replay |
| --- | --- | --- |
| Whole legal Alice words, lengths $0$–$3$ | 139 from $A$ | 170 from both $A,B$ |
| Free Bob start and each prescribed Bob start | 556 endpoint rows, 18,870 whole Bob walks | 680 endpoint rows, 22,512 whole Bob walks |
| Actual pair formulas | 2,304 point checks | 172 checks at all 43 vertices of the exact branch arrangement |
| Sorted full-row dominance | 600 point checks | 48 checks on the sorted half-square arrangement |
| Preparation/loop replacements | Exact supplied point checks | 258 arrangement-vertex checks |
| Closed uncut survivor counts | $2,3,3,3,2,1,0$ | Same, with all intermediate intervals |
| First strict-reset arcs and nonnegative potential slacks | All 12 | All 12, with exactly two zero slacks |
| Same-time preparation rows | 819 for $k=0,\ldots,12$ | 140 for $k=0,\ldots,6$ |
| Period and actually reached time-21 eigenrow | Exact matrix identities | Independent exact matrix identities; all eight start conventions reach $D$ after $L$ or $RL$, then $P^2$ |
| Lower bounds at physical prefixes | All 1,281 prefixes of $LP^{128}$ | 492 prefixes across both Alice starts and all four Bob start conventions |

The independent arrangement contains 29 distinct exact lines: every physical column-minimum branch, every sorting branch for output coordinates $1,2$, the square and diagonal boundaries, and the formula branch lines $x,y=q,q+r$ and $x-y=\pm r,\pm\theta$. On each resulting closed polygon all compared functions are affine; its vertices are among the 43 checked points. The vertex tests therefore corroborate the **entire-square** identities and inequalities, rather than sampling an unspecified mesh. The finite-horizon induction, closed interval exhaustion, path replacement, telescoping inequalities and density proof above supply the universal and infinite-duration conclusions. No Lean/kernel verification is claimed.

Attribution is essential. The original game and Question 6.1 belong to Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1. The base volume §§2–4 owns the physical coupled matrices, assignment reduction and negative-margin loss bracket. Base §§16–17,27,37 and Continuation III §§181–187 already supply closed guards, first-reset reductions, exact finite cycle certificates, duration bookkeeping and physical transfer. Continuation I §66 and this volume §195 supply the independent-index preparation-grid mechanism; (199.19) adapts it to duration-two pairs and retains the literal fee. Continuation III §§188–193 and this volume §§194–198 retain their sparse, observer, period, pressure, occupation, attraction and geometric-obstruction results. These are antecedents, not newly asserted methods.

The additional result is the sorted full-row dominance proof and its exact negative subcap application to the existing symmetric coupled core, together with the all-path accounting for this concrete eleven-edge reachable-square game. This is a `repo-derived` ordinary mathematical result, independently reviewed and exactly replayed, with no exhaustive external priority claim. The supplied source checkpoint is `next-frontiers-dec10/q61/proof.txt`; the independent checkpoint retains `section-199.txt`, `review.txt`, `independent-replay.py`, its JSON output, and the fixed-pin supplied rerun.

This explicit exact value in $K$ does not prove field membership for arbitrary primitive $K$ games, classify all negative margins of the coupled family, or make finite reset certificates complete in the unrestricted setting. It does not settle Question 6.2. The existing base Theorem 22.1 exact-output obstruction retains its stated scope; the general field-membership question remains open.

## 追加锚（本行以下为增补区）

## 200. Exact values throughout the symmetric negative-margin family and quadratic toll loss

This section follows §199 immediately. The common Theory comparison pin is `72c91e79a2a028ee7da85f8c01a6087cc24dfdb0`; its Continuation IV ends at §198, so the separately retained §199 is the immediate predecessor, not part of that pinned blob. Neither its bytes nor any preceding text are revised here. The original source remains Meyerovitch–Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, displayed game preceding equation (6) and Question 6.1. Alice chooses a whole walk, then Bob minimizes over whole legal responding walks, with free terminal vertices. The v1 status was supplied as freshly confirmed; no new live literature search is claimed.

Put $K=\mathbb Q(\sqrt2)$ in its positive real embedding. In §199's literal physical matrices, now allow independent parameters

$$
\theta\in K\setminus\mathbb Q,\qquad 0<\theta<1,\qquad
r\in K,\quad 0<r<\theta,\qquad q=1-\theta.
\tag{200.1}
$$

**Theorem 200.1 (The whole symmetric negative-margin family).** For every input (200.1), a terminating exact algorithm computes the original offline value $V_\theta(r)\in K$, decides $V_\theta(r)\ge z$ for every supplied $z\in K$, including equality, and returns an eventually periodic physical Alice strategy attaining that value from each prescribed pair of starts. Either or both starts may instead be free. The assignment cap is $0$, while

$$
-\theta/6\le V_\theta(r)<0.
\tag{200.2}
$$

For the eleven-edge game the actual positive-prefix projective reachable closure at $A$ is exactly $[0,1]^2$, for every start convention. Removing just the five preparation edges preserves the same value and attainment, yielding the six-edge core of base Definition 3.1 with its original loop cost $-1$.

For fixed irrational $\theta\in K$, the function $r\mapsto V_\theta(r)$ is continuous and finitely piecewise affine on every compact interval $[r_-,r_+]\subset(0,\theta)$ with field endpoints. All breakpoints and affine coefficients belong to $K$ and are effectively computable, retaining singleton equality cells. This is a local statement away from $r=0$.

The finite-cycle existence argument and continuity also hold as ordinary mathematics for every real irrational $0<\theta<1$ and real $0<r<\theta$. The exact finite encoding assertion above concerns the field inputs (200.1).

### 200.1. Literal physical matrices, full Bob walks and full-row dominance

Here are all costs, so the parameter change does not leave any physical edge implicit. Bob has vertices $0,1,2$ and all nine directed edges, including loops. For $d\in\{\theta,-q\}$ put

$$
a_d=\max(0,-d),\quad b_d=\min(1,1-d),\quad
D(d)=\tfrac13(-d,2d,-d),\qquad
C_X^h(d)=\begin{pmatrix}0&b_d&1\\-a_d&0&1\\0&h&0\end{pmatrix},
\qquad M_X^h(d)_{ij}=C_X^h(d)_{ij}+D(d)_j.
\tag{200.3}
$$

Obtain $M_Y^h(d)$ by exchanging indices $1,2$ in both rows and columns, and set

$$
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
$$

Alice has the four critical edges $X_d,Y_d:A\to B$ with $h=-r$, the four preparation edges $U_{X,d},U_{Y,d}:A\to B$ with matrices $M_X^1(d)-10,M_Y^1(d)-10$, the edge $U_I:A\to B$ with $R-10$, the return $R:B\to A$, and $L:A\to A$. Every physical edge has duration one; each subtraction of $10$ applies to every entry. A critical or preparation move followed by its required return has duration **two**, while $L$ has duration **one**. Alice's adjacency is $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$ with positive square; without preparations it is $\left(\begin{smallmatrix}1&4\\1&0\end{smallmatrix}\right)$ with positive square. Bob's adjacency is positive.

For prescribed Bob start $j$, initialize $S_j=0$, $S_i=+\infty$ for $i\ne j$; for free Bob start use the zero row. For each actual Alice word use

$$
F_e(S)_v=\min_u(S_u+M_e(u,v)),\qquad W(w)=\min_vF_w(S)_v.
\tag{200.4}
$$

Splitting a whole Bob walk at its last edge proves that (200.4) is its true minimum to each endpoint, followed by the free-terminal minimum. No return or reset restarts Bob. On finite rows every $F_w$ is monotone, commutes with common scalar shifts and is sup-norm nonexpansive, uniformly in the word length.

Every positive prefix ending at $A$ ends in $R$ or $L$. The return's zeroth coordinate is the input minimum and its other coordinates lie between that minimum and it plus one. Thus its row is $s\mathbf1+(0,x,y)$ with $0\le x,y\le1$. Direct column minima in (200.3) give the following exact $X$-pair output $s\mathbf1+(g,g+x',g+y')$:

$$
\begin{array}{c|c|c|c}
 &g&x'&y'\\ \hline
+&-\theta/3&\min(x+\theta,1,y+\theta-r)&y\\
-&q/3-a&(u-q)_+&\min(1,y+a)
\end{array}
\qquad u=\min(x,y-r),\quad a=(q-u)_+.
\tag{200.5}
$$

For $Y$ exchange $x,y$ and the output coordinates. For plus, before $R$ the row after removing $s-\theta/3$ is $(0,\min(q,x,y-r)+\theta,y)$, already in the square because $r<\theta$. For minus, before $R$ and after removing $s+q/3$ it is $(\min(0,x-q),u-q,y)$. Applying $R$ gives zeroth coordinate $-a$, first coordinate $u-q$, and normalized second coordinate $\min(1,y+a)$, proving (200.5), including ties.

The full-row dominance of Lemma 199.2 uses only $0<r<\theta$, not $r=\theta/2$ or the particular irrational angle. To verify this parameter scope, suppose $x\le y$. For plus put

$$
A=\min(x+\theta,1,y+\theta-r),\quad
B=\min(y+\theta,1,x+\theta-r).
$$

Advancing the smaller coordinate gives sorted last-two differences $(\min(A,y),\max(A,y))$, versus $(x,B)$ for advancing the larger one; $B\ge x$, $A\ge x$. If $B\le y$ the comparison follows, and otherwise $B$ is at most each argument defining $A$, so $B\le A$. The scalar gains agree. For minus put $u=\min(x,y-r)$, $v=x-r$, $a=(q-u)_+$ and $b=(q-v)_+$. Then

$$
0\le u-v=\min(r,y-x)\le y-x,\qquad 0\le b-a\le y-x.
$$

The gains obey $q/3-a\ge q/3-b$, and the already sorted difference pairs

$$
((u-q)_+,\min(1,y+a)),\qquad
((v-q)_+,\min(1,x+b))
$$

are componentwise ordered. Indeed the active difference decreases from its input coordinate, the parked difference increases, and $y+a\ge x+b$. Adding the ordered gains proves a comparison of the **full raw score rows**, rather than merely their normalized differences.

For any fixed remaining number of critical pairs the optimized terminal minimum is monotone in raw scores and symmetric under exchanging indices $1,2$. Finite-horizon induction therefore permits an optimal action to advance a smaller coordinate at each pair. A sorted input $(0,x,y)$ is dominated by $(0,x,1)$. On this boundary choose the first coordinate on ties; the parked coordinate stays exactly $1$. Consequently every two-score core optimum is bounded above by the following scalar boundary optimum:

$$
f_+(x)=\min(x+\theta,1),\quad g_+(x)=-\theta/3;
\qquad
f_-(x)=\max(0,\min(x,1-r)-q),\quad g_-(x)=q/3-(q-x)_+.
\tag{200.6}
$$

A boundary row is a comparison row, with no literal reachability assumption. Conversely any fixed boundary word transfers to every actual finite input with a bounded raw-score discrepancy by nonexpansiveness. These are value comparisons; they do not identify the actual two-coordinate wordwise state with one scalar.

### 200.2. Closed guards, a terminating finite reset graph and attainment

The closed uncut guards are $I_+=[0,q]$ and $I_-=[q,1-r]$, with translations $\theta$ and $-q$. Strict cuts lead to exactly the three possible seeds $0,1,s_*=\theta-r$. At $x=q$, plus gives $1$ and minus gives $0$: both uncut choices are retained, although these interval representatives can have different subsequent choices. Minus at $x=1-r$ is uncut. No guard imposes a legality restriction on Alice; outside it (200.6) is the actual lossy update.

Every uncut step induces rotation by $\theta$ on $\mathbb R/\mathbb Z$, and every uncut input avoids the open band $(1-r,1)$. The sets $(1-r,1)-k\theta$, $k\ge0$, cover the circle by irrational density. Compactness gives a finite initial subcover and hence a uniform finite bound on all-uncut word length from **every real interval input**, including guard contacts and the representatives $0,1$.

The bound is effectively found on field inputs. Start with the closed initial interval $[0,1]$ and displacement $d=0$. For each next sign, intersect the current initial interval with $I_\pm-d$, retaining the branch exactly when the left endpoint is at most the right endpoint, then add the corresponding translation to $d$. Stop at the first empty depth $N$. The preceding cover argument proves termination, and exact order in $K$ retains singleton intervals. Thus every first strict cut occurs within $N$ pairs.

From each seed enumerate every closed uncut prefix followed by its first strict cut. Record its destination seed, gain $G=\sum g$ and physical duration $D=2\lvert w\rvert$. This is a finite directed multigraph of literal physical paths. It has a cycle: plus at seed $1$ is a self-loop. Compute

$$
v=\max_{\text{simple directed seed cycles }C}
\frac{\sum_{a\in C}G_a}{\sum_{a\in C}D_a}\ \in K.
\tag{200.7}
$$

Parallel arcs retain their separate durations. To determine its sign define

$$
\ell_a(x)=-g_a(x)-\frac{f_a(x)-x}{3}.
\qquad
\begin{array}{c|c}
\text{input and action}&\ell_a(x)\\ \hline
 +,\ x\le q&0\\
 +,\ x>q&(x-q)/3\\
 -,\ q\le x\le1-r&0\\
 -,\ x<q&2(q-x)/3\\
 -,\ x>1-r&(x-1+r)/3
\end{array}
\tag{200.8}
$$

Every strict cut has positive loss. The displacement potential telescopes on a seed cycle, so its gain is minus its total loss. Each cycle contains a cut, proving $v<0$. The plus self-loop at $1$ has rate $-\theta/6$, proving the other inequality in (200.2).

For any boundary word, the initial piece through its first cut has at most $N$ pairs and the terminal uncut piece fewer than $N$. The intervening seed arcs have centered weights $G_a-vD_a$ with no positive cycle. Deleting cycles leaves a path of at most two arcs and bounded centered gain. The bounded initial and terminal pieces therefore give

$$
\sum g\le v\,(\text{physical duration})+C_{\theta,r},
\tag{200.9}
$$

uniformly over all boundary inputs and words. The same bound holds for every square-input core word by the full-row comparison. An attaining cycle gives a physical period $P$ and a row $C=(0,t,1)$ at its initial seed such that

$$
F_P(C)=C+|P|v\mathbf1.
\tag{200.10}
$$

This identity uses the entire physical min-plus product, including every return. It says each whole-period Bob path $i\to j$ costs at least $|P|v+C_j-C_i$. Repetition telescopes the endpoint terms. After the actual entry $L$ from $A$, or $RL$ from $B$, all Bob start conventions give the finite row $-\mathbf1$. Its sup-norm distance to $C$ is at most $2$, so nonexpansiveness transfers (200.10) to this actual row with a uniformly bounded error over arbitrarily many periods. Every final partial period is bounded too. Thus the single tail $P^\infty$, with that start-dependent entry, attains rate $v$ at every physical horizon and controls every whole Bob response.

### 200.3. Preparations, the one-edge loop, arbitrary starts and the reachable square

Every unshifted preparation entry is at most $2$. From $s\mathbf1+(0,x,y)$ a preparation pair therefore has zeroth output at most $s-8$ and every output at most $s-7$. In contrast (200.5) gives every coordinate of a critical $X_-$ pair at least

$$
s-2q/3-r>s-1,
\qquad c=1-2q/3-r>q/3>0.
\tag{200.11}
$$

It dominates a preparation pair by at least $6$ at the same duration, and dominates $L$ by at least $c$ while taking **one extra physical edge**. Replace these letters successively in a word beginning and ending at $A$. Monotonicity and scalar equivariance propagate the comparisons through all later literal edges. If the original word has length $m$, $b$ loops and $p$ preparation pairs, the resulting pure core word has length $m+b$ and its row exceeds the old row by at least $(cb+6p)\mathbf1$. Applying (200.9) gives

$$
W(w)\le v(m+b)+C_{\theta,r}-cb-6p\le vm+C_{\theta,r}.
\tag{200.12}
$$

The same replacement works for any negative core upper slope. In particular the extra elapsed time is kept and has the correct sign; a pair is never counted as a one-edge loop.

From a prescribed singular Bob start, the first complete pair has finite row, zeroth coordinate at most $2$, and ends in the square. An initial $L$ already gives $-\mathbf1$. From Alice start $B$ the first $R$ gives a finite square row with minimum zero. A final unmatched $A\to B$ edge adds at most $2$ to the upper bound, because every entry is at most $2$. These bounded prefix and suffix corrections prove $H_n\le nv+O_{\theta,r}(1)$ for every start convention. The period lower bound proves the matching lower estimate and hence $V_\theta(r)=v$. Exact order in $K$ now decides every closed threshold, including equality. The same proof, using no preparation in the lower strategy, proves equality of the six- and eleven-edge values.

For completeness the original two-score closure is retained. After $L$, take $a$ balanced $U_X$ rotation pairs, then $k-a$ copies of $U_IR$, followed by $b$ balanced $U_Y$ rotation pairs and $k-b$ copies of $U_IR$, where $0\le a,b\le k$. Balanced signs advance a coordinate by $\theta$ modulo one, and $U_IR$ fixes the projective square. With $x_j=\{j\theta\}$ the **actual charged row** at physical time $1+4k$ is

$$
(-1-20k)\mathbf1+
\tfrac13\bigl(-(x_a+x_b),\ 2x_a-x_b,\ 2x_b-x_a\bigr).
\tag{200.13}
$$

Irrationality makes the independent grids dense in $[0,1]^2$. The physical return/loop property gives the opposite inclusion. From start $B$ prepend $R$; the same claim holds after a bounded time shift and for every Bob start. This is the normalized closure of positive prefixes at $A$, excluding a possible singular time-zero row. It is not a finite reachable state graph.

Each critical matrix has diagonal assignment mean zero. The residual nontrivial permutation cycle sums are $b_d-a_d$, $1$, $1-r$, $b_d+1$, and $1-r-a_d$, all positive since $0<r<\theta$; column offsets have zero total. The return likewise has unique minimizing diagonal assignment of mean zero. Preparations have mean $-10$, and $L$ mean $-1$. The assignment cap is therefore exactly zero throughout (200.1).

### 200.4. Finite affine parameter cells away from zero

Fix $\theta$ and $[r_-,r_+]\subset(0,\theta)$ as in Theorem 200.1. For every parameter in this interval, its uncut guards are contained in those at $r_-$. The closed-interval computation at $r_-$ thus uniformly bounds all uncut prefix lengths. Only finitely many candidate seed-arc words need be considered.

Along a candidate arc each uncut state is its seed plus a known sum of $\theta$ and $-q$, hence affine in $r$ with coefficients in $K$. Guard membership, the final strict-cut test and the branch of $g_-$ are affine comparisons. Their finitely many roots partition the interval into open cells and singleton contacts on which the arc list is fixed and every arc reward is affine. Cycle durations are fixed positive integers, so (200.7) is a maximum of finitely many affine functions on each such cell. Subdividing at their crossings gives a finite affine diagram with field breakpoints. Identically equal comparisons cause no division or omitted equality cell.

Each literal physical payoff is Lipschitz in $r$ with constant at most one. Hence the same fixed-horizon max-over-Alice, min-over-whole-Bob payoff changes by at most $n|r-r'|$. Dividing by $n$ and using the proved limits yields

$$
|V_\theta(r)-V_\theta(r')|\le|r-r'|.
\tag{200.14}
$$

This proves continuity across all cell endpoints, including changes from strict cuts to closed contacts. No uniform finite diagram near $r=0$ is asserted, consistently with base Theorem 4.1.

### 200.5. A quadratic gap for every small real toll of bounded type

**Theorem 200.2 (Quadratic order, not an optimal coefficient).** Let $0<\theta<1$ be any irrational whose continued-fraction partial quotients are at most an integer $A_*$. For either literal physical game above, every real $0<r<\theta/2$ satisfies

$$
\frac{r^2}{576(A_*+1)}\le -V_\theta(r)\le\frac{r^2}{4}.
\tag{200.15}
$$

All separately prescribed or free starts have this same value. In particular, for $\theta=\sqrt2-1$, one may take $A_*=2$ and obtain

$$
\frac{r^2}{1728}\le -V_\theta(r)\le\frac{r^2}{4}
\qquad(0<r<\theta/2).
\tag{200.16}
$$

Thus $-V_\theta(r)=\Theta_\theta(r^2)$ for all sufficiently small real tolls, not merely along field inputs or convergents. At $r=0$ the uncut boundary rotation and the cap give $V_\theta(0)=0$.

*Proof of the lower bound on the gap.* A convergent $P/Q$ has $|\theta-P/Q|<1/Q^2$. The $Q$ points of a phase-translated rational orbit form a $1/Q$ grid; moving each by less than $1/Q$ shows that the corresponding irrational orbit segment has covering radius strictly less than $3/(2Q)$. Choose $N$ to be the first convergent denominator at least $12/r$. The denominator recurrence gives

$$
N<12(A_*+1)/r,
\qquad\{z+j\theta:0\le j<N\}\text{ is an }r/8\text{-net for every }z.
\tag{200.17}
$$

For either scalar action and every interval input, including contacts, (200.6)–(200.8) give

$$
d_{\mathbb R/\mathbb Z}(f_a(x),x+\theta)\le3\ell_a(x).
\tag{200.18}
$$

On uncut steps the distance is zero. The discrepancies at plus cuts and high minus cuts are respectively $x-q=3\ell$ and $x-1+r=3\ell$. At a low minus cut the circle distance is at most $q-x=3\ell/2$. These bounds include $0,1$ and avoid any false choice of a fixed circle representative.

Suppose an arbitrary $N$-step scalar trajectory had total loss less than $r/24$. By (200.18), its input at each time $t<N$ is within $r/8$ of the ideal orbit $x_0+t\theta$. The net (200.17) has a point within $r/8$ of $1-r/2$, so some actual input satisfies

$$
1-3r/4<x_t<1-r/4.
$$

The circle ball is strictly inside $(0,1)$, so these are the actual interval representatives. Such a state lies in the forbidden band and exceeds $q$. A minus action loses more than $r/12$. A plus action loses more than $(\theta-3r/4)/3>5r/12$, since $\theta>2r$. Either contradicts the assumed total budget. Therefore every $N$-block, for every initial state and sign word, loses at least $r/24$. Telescoping (200.8), a word of $k$ pairs has

$$
\sum_{j<k}g_j=\frac{x_0-x_k}{3}-\sum_{j<k}\ell_j
\le-\frac{kr}{24N}+\frac13+\frac r{24}.
\tag{200.19}
$$

The physical slope is $-r/(48N)$, because each pair has two edges. Full-row dominance and the replacements in (200.12) apply to this negative slope. The bounded prefix and terminal estimates above give, safely,

$$
H_m\le-\frac{mr}{48N}+12\qquad(m\ge1)
\tag{200.20}
$$

for every original physical word and every start convention. To check the constant, the core remainder in (200.19) is less than one; discarding at most three initial edges and one final edge costs at most $2$ in initial minimum and $2$ in terminal gain, plus at most four times $r/(48N)<1$. Short horizons obey the same loose bound directly. Division by $m$ and (200.17) prove the left side of (200.15). This proof never assumes a positive minimum loss at all strict cuts; such a minimum would be false.

*The precise prior quadratic upper.* Let $x_j=\{j\theta\}$ and prescribe plus when $x_j<q$, minus when $x_j>q$. Irrationality excludes $x_j=q$. At $r=0$ the boundary comparison rows

$$
C_j=-\tfrac{x_j}{3}\mathbf1+(0,x_j,1)
$$

evolve exactly by these pairs. At positive $r$ the same pair on $C_j$ is componentwise at least $C_{j+1}-e_j\mathbf1$, where $e_j=(x_j-1+r)_+$. On plus steps nothing changes; on minus steps only the active output can drop, by exactly $e_j$. Equality $x_j=1-r$ has $e_j=0$. Iterating by monotonicity gives

$$
F_{\text{first }k\text{ pairs}}(C_0)\ge C_k-\sum_{j<k}e_j\mathbf1.
\tag{200.21}
$$

The actual $L$ row satisfies $-\mathbf1\ge C_0-2\mathbf1$. Thus this is a physical whole-response lower bound after a real entry, with a bounded terminal row. Equidistribution gives mean loss per pair

$$
\lim_{k\to\infty}\frac1k\sum_{j<k}e_j
=\int_0^1(x-1+r)_+\,dx=r^2/2.
$$

Dividing by **two physical edges** proves $V_\theta(r)\ge-r^2/4$. Entry from $B$ and a partial last pair have bounded cost. This is the prior equidistribution/monotonicity mechanism, here written on a fixed boundary comparison word to make the arbitrary-irrational and all-real-toll extension explicit. It is not a new quadratic upper estimate. Together with the previous argument it proves (200.15). ∎

At the comparison pin, base Theorem 3.2 already states, for $\theta=\sqrt2-1$ and field $0<r\le1$, the following precise bracket for its original six-edge value $V_{\rm base}(h)$:

$$
\frac{r}{12\left\lceil120(1+\log(10/r))/r\right\rceil}
\le -V_{\rm base}(-r)\le r^2/4.
\tag{200.22}
$$

For $0<r<\theta$, Theorem 200.1 identifies $V_{\rm base}(-r)$ with the eleven-edge $V_\theta(r)$. The new lower estimate removes the logarithmic loss on the stated small-toll interval. Formula (200.22), with its original range and exact upper constant, is retained as prior content, not silently replaced outside the range of Theorem 200.2.

### 200.6. Correct one-sided records and genuinely periodic return certificates

The following supplementary construction retains the full one-sided record sequence; an alternating subsequence of convergents need not be that sequence. Define

$$
\delta(n)=\lceil n\theta\rceil-n\theta=1-\{n\theta\},
$$

and let $(n_j,\delta_j)$ be **all** successive strict descending records, beginning with $(1,q)$. Density makes them infinite with $\delta_j\downarrow0$. Set

$$
\gamma=\frac1{4(A_*+1)},\qquad D=6(A_*+1),\qquad C=D/\gamma=24(A_*+1)^2.
$$

For every $m\ge1$ and integer $p$, $|m\theta-p|>\gamma/m$. Indeed choose the first convergent denominator $Q\ge2m$, so $Q<2(A_*+1)m$. Coprimality and $Q>m$ give the nonzero integer $mP-Qp$. The convergent estimate yields

$$
1\le|mP-Qp|<Q|m\theta-p|+m/Q,
$$

whence $|m\theta-p|>1/(2Q)>\gamma/m$.

To beat record $\delta_j$, take the first convergent denominator $Q\ge6/\delta_j$. Its orbit has covering radius less than $\delta_j/4$. Targeting $1-\delta_j/2$ gives some $1\le n<Q$ with $0<\delta(n)<\delta_j$. Thus

$$
n_{j+1}<D/\delta_j,\qquad
\delta_{j+1}>\gamma/n_{j+1}>(\gamma/D)\delta_j.
\tag{200.23}
$$

For $0<r<\min(\theta/2,q/(2C))$, choose the last record with $\delta_j\ge r$ before the first record strictly below $r$. Equality $\delta_j=r$ is expressly permitted. Write $(n,\delta)=(n_j,\delta_j)$. Then

$$
r\le\delta<Cr<q,\qquad
\frac{\gamma}{Cr}<n<\frac D r.
\tag{200.24}
$$

The lower time bound follows from $\delta>\gamma/n$; the upper follows by applying the preceding bound in (200.23) to the preceding record, whose distance is greater than or equal to $r$. The smallness assumption ensures that a preceding record exists.

Starting at seed $0$, follow the ordinary rotation signs for $n-1$ pairs. For $1\le k<n$, strict record minimality gives $\{k\theta\}<1-\delta\le1-r$, so every such input is uncut. The last input is literally

$$
\{(n-1)\theta\}=q-\delta\in[0,q).
$$

Use minus instead of plus there. It is a strict low cut to seed $0$, with adjusted loss $2\delta/3$. The total gain is therefore $-2\delta/3$ and the actual physical period has duration $2n$, giving rate

$$
-\frac{\delta}{3n}.
\tag{200.25}
$$

The row $(0,0,1)$ is an eigenrow of that literal period. Entry by $L$ or $RL$ and nonexpansiveness give a genuinely eventually periodic strategy against every whole Bob response. The record choice and all guard tests retain equality $\delta=r$; the forbidden band is open. This produces periods of duration $\Theta_\theta(1/r)$ with loss $O_\theta(r^2)$. For example (200.24) gives the weaker constant $-V_\theta(r)\le768(A_*+1)^5r^2$; the sharper prior $r^2/4$ in (200.15) remains the value bound used above. For $\theta=\sqrt2-1$, record time $7$ already illustrates why convergents alone cannot be used as the full record list.

### 200.7. Verification, attribution and the exact remaining quantifier

The two retained proof checkpoints are `next-frontiers-dec10/q61-symmetric-family/proof.txt` and `next-frontiers-dec10/q61-toll-diophantine/proof.txt`. The latter's earlier comparison pin is not substituted for the common pin above. This review read the original cached v1 TeX's displayed game and Q6.1, and the relevant pinned base and continuation results, with §199 as the separately retained immediate predecessor. The original formula has Bob in $G$; the preceding prose's Bob-in-$H$ typo is not used to change the game.

An independently implemented exact checker, importing neither supplied checker, uses rational pairs in $K$ with exact order. At nine parameter choices spanning three irrational angles and $r/\theta=1/4,1/2,3/4$, it checks 2,124 literal pair identities, 600 sorted full-row comparisons, 3,186 replacement comparisons, 138 scalar loss/distance identities or inequalities, and 15,876 enumerated whole Bob walks from both Alice starts and all prescribed/free Bob start conventions. It independently constructs the closed uncut trees and seed graphs, verifies all 103 arc dual inequalities, and multiplies each attaining period through the literal $3\times3$ matrices. It recovers §199's exact value and closed-tree counts at its specialization, and checks five record-equality periods, including time $7$. These finite checks corroborate arithmetic; the universal real-input, all-word, all-parameter and asymptotic assertions follow from the proofs above. No Lean/kernel verification is claimed.

The original graph game and question belong to Meyerovitch and Young. Base §§2–4 supply the physical coupled matrices, assignment bound, negative-margin bracket and finite-profile obstruction. Base §§16–17,27,37, Continuation I §§63–65 and Continuation III §§181–187 already supply closed guards, finite uncut-lifespan branches, first-reset cycles, physical durations and transfer from comparison rows. Their one-dimensional reset mechanism is reused after §199's sorted full-row dominance, whose parameter-uniform scope was checked here. The actual independent preparation grid is an adaptation of Continuation I §66 and Continuation IV §195, with duration-two pairs and the full fees retained. Continuation III §§188–193 and Continuation IV §§194–198 retain their separate sparse, observer, perturbation, pressure, occupation and rounding results; in particular §193's nonnegative off-diagonal increment hypothesis does not cover the present negative coupling.

Relative to §199, the advance is exact computation for the entire parameter family (200.1), a finite local affine diagram away from zero, and the uniform bounded-type quadratic **lower** bound on the gap. The exact constant $1/4$ in the quadratic upper bound is prior. The full one-sided record argument is a supplementary physical periodic certificate. These are `repo-derived` ordinary mathematical results with an independent review and finite exact corroboration, without an exhaustive external priority claim. No all-index Pell formula or normalized limiting coefficient is asserted here; any such refinement is a separate follow-up.

No physical quantifier remains missing **within this symmetric family**: the proof covers every $0<r<\theta$ in the exact field algorithm, every small real toll in Theorem 200.2, every legal Alice word including preparations and loops, every whole legal Bob response, all prescribed/free starts, free terminal endpoints and all physical horizons. It does not solve arbitrary primitive graph pairs or arbitrary $K$ payoff tables, nor nonsymmetric couplings without the full-row dominance. In particular universal field membership remains open. The broader phrase “general exact decidability remains open” would be inaccurate without a representation qualification: pinned base Theorem 22.1 already excludes an always-terminating exact-output algorithm **with decidable zero comparison**, even under a field-membership promise. That obstruction is retained with its stated scope; it is not a consequence of this family computation. No conclusion about Question 6.2 is asserted.

## 追加锚（本行以下为增补区）

## 201. Exact Pell scales and a second physical subsequence with a different quadratic coefficient

This section uses Theory revision `72c91e79a2a028ee7da85f8c01a6087cc24dfdb0`, the separately approved §199 (`q61-review/section-199.txt`), and the separate §200 symmetric-family proof (`q61-symmetric-family/proof.txt`). The shared pinned Continuation IV itself ends at §198. The first formula below and its finite-lattice method are due to the supplied `q61-pell-classification/proof.txt`; they have been independently audited and exactly replayed. The extension here is the second multiplier, its complete mixed-cycle comparison, and the resulting nonconvergence.

Write

$$
\theta=\sqrt2-1,\quad q=1-\theta,\quad \lambda=1+\sqrt2=\theta^{-1},
\qquad D(r)=-V(r),
\tag{201.1}
$$

where $V(r)$ is the original free-terminal offline value of the eleven-edge physical symmetric family of §200 at fixed $\theta$. Every critical sign is followed by its actual return $R$: one pair has **two physical edges**. No Bob endpoint is fixed or restarted at a certificate boundary.

**Theorem 201.1.** Let $Q_0=1,Q_1=2,Q_{j+1}=2Q_j+Q_{j-1}$. For every integer $j\ge2$,

$$
\frac{D(\theta^j)}{\theta^{2j}}
=\frac{3\sqrt2-4}{3(1+\theta^{2j+2})}.
\tag{201.2}
$$

For every integer $k\ge1$, put $t=\theta^{2k}$. Then

$$
D(3t/2)=\frac{t(7/2-2\sqrt2)}{6Q_{2k}},
\qquad
\frac{D(3t/2)}{(3t/2)^2}
=\frac{44-30\sqrt2}{27(1+\theta^2t^2)}.
\tag{201.3}
$$

For (201.2), an optimal cycle is the $s\to s$ high-minus return, where $s=\theta-r$. Its pair length and threefold adjusted loss are

$$
(N,\ell)=
\begin{cases}
(Q_j,\theta r),&j\text{ even},\\
(Q_j+Q_{j-1},qr),&j\text{ odd}.
\end{cases}
\tag{201.4}
$$

For (201.3), the optimal simple reset cycle is the mixed cycle

$$
0\xrightarrow{H}s\xrightarrow{L}0,
\quad
(n_H,\ell_H)=(Q_{2k-1}+1,t/2),
\quad
(n_L,\ell_L)=(Q_{2k}-Q_{2k-1}-1,\theta^2t).
\tag{201.5}
$$

Its physical period has $2Q_{2k}$ edges. Both conclusions hold for every prescribed pair of starts and also free starts, with free terminal vertices, all physical preparations and loops, and arbitrary sign and axis choices in the competing game.

In particular,

$$
\lim_{k\to\infty}\frac{D(\theta^{2k})}{\theta^{4k}}
=C_1:=\frac{3\sqrt2-4}{3},
\qquad
\lim_{k\to\infty}\frac{D(3\theta^{2k}/2)}{(3\theta^{2k}/2)^2}
=C_2:=\frac{44-30\sqrt2}{27}<C_1.
\tag{201.6}
$$

Thus $D(r)/r^2$ has no limit at $0^+$, even along field-valued $r$. This does not decide the unrestricted original Question 6.1: every value displayed here belongs to $\mathbb Q(\sqrt2)$.

### 201.1. Physical scalar reduction and closed endpoints

The §199 full-score-row dominance and §200 family argument reduce the value to the boundary comparison row $C_x=(0,x,1)$. Its actual pair maps and scalar gains are

$$
\begin{array}{c|c|c|c}
 &f(x)&g(x)&\text{closed uncut guard}\\\hline
+&\min(x+\theta,1)&-\theta/3&[0,q]\\
-&\max(0,\min(x,1-r)-q)&q/3-(q-x)_+&[q,1-r].
\end{array}
\tag{201.7}
$$

Set $\ell=-3g(x)-(f(x)-x)$. An uncut step has $\ell=0$; the strict cuts are

$$
\begin{array}{c|c|c|c}
\text{type}&\text{strict condition}&\text{target}&\ell\\\hline
P&x>q&1&x-q\\
L&x<q&0&2(q-x)\\
H&x>1-r&s&x-1+r.
\end{array}
\tag{201.8}
$$

The displacement correction telescopes on a seed cycle. Consequently

$$
D(r)=\min_{\text{seed cycles}}\frac{\sum_e\ell(e)}{6\sum_e n(e)},
\tag{201.9}
$$

where $n(e)$ counts pairs in a first-strict-cut arc. Every cycle ratio is a duration-weighted average of vertex-simple cycle ratios, so at most three arcs suffice. All cut losses are strictly positive.

At literal seed $1$, both outgoing arcs have one pair: $P$ to $1$ with $\ell=\theta$, and $H$ to $s$ with $\ell=r$. In particular one may not reduce this seed to $0\pmod1$ before testing the physical guards. At $q$, both actions are uncut: plus produces literal $1$, minus literal $0$. At $1-r$, minus is uncut. These endpoint conventions are used throughout.

### 201.2. A finite integer basis and a uniform duration bound

Temporarily write $t=\theta^j$, $j\ge2$, and $r=at$, with $a=1$ or $a=3/2$; the latter is used only for even $j$. Let $P_0=0,P_1=1$ satisfy the Pell recurrence. Induction gives

$$
Q_i\theta-P_i=(-1)^i\theta^{i+1},
\qquad Q_i=\frac{\lambda^{i+1}-(-\theta)^{i+1}}{2\sqrt2}.
\tag{201.10}
$$

Put $n_0=Q_{j-1},p_0=P_{j-1},n_1=Q_j,p_1=P_j$, $\epsilon=(-1)^{j-1}$, $\sigma=-\epsilon$. Since $n_0p_1-n_1p_0=\epsilon$, every integer pair $(m,p)$ has a unique expression

$$
(m,p)=A(n_0,p_0)+B(n_1,p_1),\qquad A,B\in\mathbb Z.
$$

Define

$$
E=\frac{m\theta-p}{t}=\epsilon(A-\theta B),\qquad u=A+\lambda B.
\tag{201.11}
$$

Exactly, without taking a limit,

$$
n_0t=\frac{1-\sigma t^2}{2\sqrt2},\qquad
n_1=\lambda n_0+\sigma t,\qquad
m=n_0u+\sigma Bt.
\tag{201.12}
$$

This is an integer-coordinate argument; a bounded box in the dense field $\mathbb Q(\sqrt2)$ would not be finite.

Let $Q=Q_{j+2}$. Comparing the first $Q$ rotation points with the grid of the convergent $P_{j+2}/Q$ gives covering radius less than $3/(2Q)$. Each point differs from its grid point by less than $1/Q$, and the grid radius is $1/(2Q)$. The Pell formula gives

$$
3<Qt<5,\qquad n_0t>1/3,\qquad t\le\theta^2<1/5.
\tag{201.13}
$$

Thus the radius is strictly less than $t/2\le r/2$. Every orbit hits the open forbidden interval $(1-r,1)$ among pre-action times $0,\ldots,Q-1$. An uncut physical step rotates by $\theta$ on the circle and cannot act from that open interval. Therefore every first-cut arc has

$$
n(e)\le Q<5/t.
\tag{201.14}
$$

The argument also covers any endpoint branch; it does not create an uncut step from literal $1$.

Let $J_0$ be the first forbidden circular time from seed $0$. For seed $s$, continue through literal $0$ at any $q$ contact and let $J_s=j_{\rm pre}+1$ at the first forbidden point. The exact first-hit tests are

$$
\begin{array}{c|c}
0&-a<E<0,\quad m=J_0,\\
s&0<E<a,\quad m=J_s.
\end{array}
\tag{201.15}
$$

Existence with $m\le Q$ follows before any discard rule is used. Their small errors already put these hits in either integer box justified below.

### 201.3. Independently audited first scale

For $a=1$, retain $\ell\le8t$. The proof of this discard rule is as follows. The first-hit enumeration gives

$$
\begin{array}{c|cc|cc}
j& (A,B)_{J_0}&E_{J_0}&(A,B)_{J_s}&E_{J_s}\\\hline
\text{even}&(1,1)&-q&(0,1)&\theta\\
\text{odd}&(0,1)&-\theta&(1,1)&q.
\end{array}
\tag{201.16}
$$

For $j\ge10$ this enumeration is proved complete by the box/order bounds immediately below, applied first just to $|E|<1$. The corresponding $sH$ return satisfies $D\le d_st/(6N_s)<t^2/12$; indeed $d_s/u_s=\theta^2$ and

$$
N_st=\frac{u_s}{2\sqrt2}(1+\theta^2t^2),\qquad
4\sqrt2\theta^2<1,
\tag{201.17}
$$

where the last inequality is $288<289$. Every improving simple cycle has total pair length $<15/t$, by (201.14), hence total $\ell<15t/2$. No arc with $\ell>8t$ can improve the exhibited return.

Any retained cut has $|E|\le9$ and $0\le m\le Q+1$, so $m/n_0<16$. With $v=\epsilon E=A-\theta B$ and $\alpha=n_1/n_0\ge2$,

$$
B=\frac{m/n_0-v}{\alpha+\theta},\qquad
|B|<\frac{25}{2+\theta}<11,\quad |A|<9+11\theta<14.
\tag{201.18}
$$

Use the safe closed box $|A|\le14,|B|\le11$. For the difference of two distinct vectors, the nonzero algebraic integer $\Delta u=\Delta A+\lambda\Delta B$ has integer norm of magnitude at least one and conjugate magnitude $<28+22\theta<38$. Thus $|\Delta u|>1/38$. For $j\ge10$, $n_0\ge Q_9=2378$ and $t\le\theta^{10}<1/6000$, giving

$$
\operatorname{sgn}(\Delta m)=\operatorname{sgn}(\Delta u),\qquad
|\Delta m|>n_0/38-22t>2.
\tag{201.19}
$$

This includes comparison with zero, proves positivity of actual times, and stabilizes every offset of one or two pairs. Minimizing $u>0$ under (201.15) in the box gives exactly (201.16).

The following rules determine every retained arc. Write $d=\ell/t$, $n=An_0+Bn_1+c$.

$$
\begin{array}{c|c|c|c|c|c}
\text{source}&\text{type}&\text{target}&E&d&c\\\hline
0&P&1&E>0&E&0\\
0&L&0&E<0&-2E&0\\
0&H&s&-a<E<0&a+E&1\\
s&P&1&E>a&E-a&-1\\
s&L&0&E<a&2(a-E)&-1\\
s&H&s&0<E<a&E&0\\
1&H&s&\text{immediate}&a&1.
\end{array}
\tag{201.20}
$$

For P/L from $0$, $m=n$; for P/L from $s$, $m=n+1$. Their safe-prefix tests are respectively $m\le J_0+1$, $m\le J_s+1$. By (201.19) these are precisely $u\le u(J_0)$, $u\le u(J_s)$. For H from $0$, $m=n-1$, while for H from $s$, $m=n$; use the first-hit vectors. These offsets follow by substituting the actual pre-action phases $\{(n-1)\theta\}$, respectively $\{n\theta-r\}$, into (201.8).

For reproducibility the complete retained P/L vectors at $a=1$ are

| Parity | Source/type | All $(A,B)$ |
| --- | --- | --- |
| even | $0P$ | $(-2,1),(-4,2),(-6,3),(-1,1),(-3,2),(-5,3),(0,1),(-2,2),(-4,3)$ |
| even | $0L$ | $(3,-1),(1,0),(2,0),(3,0),(1,1)$ |
| even | $sP$ | $(-7,3),(-2,1),(-4,2),(-6,3),(-1,1),(-3,2),(-5,3)$ |
| even | $sL$ | $(1,0),(2,0),(0,1)$ |
| odd | $0P$ | $(5,-2),(3,-1),(1,0),(6,-2),(4,-1),(2,0),(7,-2)$ |
| odd | $0L$ | $(-2,1),(-1,1),(-3,2),(0,1)$ |
| odd | $sP$ | $(5,-2),(3,-1),(6,-2),(4,-1),(2,0),(7,-2),(5,-1),(3,0),(8,-2)$ |
| odd | $sL$ | $(-2,1),(-1,1),(0,1),(-2,2),(1,1)$ |

Add the two H arcs from (201.16) and the immediate $1H$ arc. At odd $j$, add the extra $sH$ arc $(A,B,c,d)=(1,0,0,1)$: the unique positive-time solution of $E=1$ first hits $q$, and choosing plus produces literal $1$ followed by H. Choosing minus continues the main itinerary. At even $j$, the $E=1$ vector has negative time and supplies no branch. The contact $x=1-r$ has zero H loss and is uncut. Seed $0$ cannot reach $q$ by irrationality. No other endpoint branches exist.

The resulting graphs have 27 even and 29 odd arcs. Every arc satisfies

$$
d-\theta^2u+h(\mathrm{src})-h(\mathrm{dst})\ge0,
\quad
h=(\theta^2,\theta^2,0)\text{ even},\quad h=(0,0,0)\text{ odd},
\tag{201.21}
$$

with vertex order $(0,1,s)$. All signs are exact signs of $a+b\sqrt2$. The offsets in (201.20), including the immediate $1H$, satisfy

$$
c=\beta(\mathrm{dst})-\beta(\mathrm{src}),\qquad\beta=(0,0,1).
\tag{201.22}
$$

Thus every cycle has zero total offset; the one-pair immediate edge has not been omitted.

For an arbitrary simple cycle let $d=\sum d(e)$, $A=\sum A(e)$, $B=\sum B(e)$, $u=A+\lambda B>0$. Compare with the main $sH$ arc $(d_s,A_s,B_s,u_s)$, where $B_s=1$. Put

$$
M=du_s-d_su,\qquad N=dB_s-d_sB.
$$

By (201.12) and (201.22), the desired exact duration comparison is

$$
\begin{aligned}
2\sqrt2t\,(dN_s-d_s n_{\rm cyc})
&=F_\sigma(z):=M+\sigma z(2\sqrt2N-M)\ge0,\\
&\hspace{35mm} z=t^2.
\end{aligned}
\tag{201.23}
$$

All 43 even and 55 odd simple cycles were enumerated, including every mixed cycle. The exact check is $F_\sigma(0)\ge0$, $F_\sigma(\theta^{20})\ge0$. Affinity proves (201.23) for every $j\ge10$. In each graph only the main $sH$ cycle has zero at either endpoint. Among the other cycles the minima are

$$
\min M=\sqrt2,\qquad
\min F_\sigma(\theta^{20})=-559334148+395508970\sqrt2>0.
\tag{201.24}
$$

The latter is positive because its rational coefficient is negative and its norm is $-1582035896<0$. Every stored cycle and arc slack was independently reconstructed. This finite endpoint check is stronger than only the limiting potential (201.21).

For $j=2,\ldots,9$, the independent literal scalar tree branches at every zero-loss contact and enumerates every first strict cut, rather than imposing the stabilized diagram. The full arc counts are

$$17,35,75,175,413,991,2383,5747,$$

the retained counts are $17,26,27,29,27,29,27,29$, and the complete retained simple-cycle counts are $21,44,43,55,43,55,43,55$. The return (201.4) is present, has rate $<t^2/12$, and every other retained cycle is at least its rate by exact cross multiplication. Thus the same proved discard rule applies at every transient scale. Combining this with (201.17) proves (201.2) for all $j\ge2$.

### 201.4. The second multiplier: first hits, a proved discard bound and all retained arcs

Now $j=2k$, $t=\theta^{2k}$, $a=3/2$, $\epsilon=-1$, $\sigma=1$. The normalization (201.11) remains by $t$, so the first-hit thresholds are exactly

$$
-3/2<E<0,\qquad 0<E<3/2.
\tag{201.25}
$$

For the covering-bound first hits, $|E|<3/2$ and $m\le Q$; (201.18) already puts them in a fixed box. The ordering argument in the larger box below then proves their complete first-hit enumeration at every $j\ge10$:

$$
(A,B,E,u)_{J_0}=(1,0,-1,1),\qquad
(A,B,E,u)_{J_s}=(-1,1,\sqrt2,\sqrt2).
\tag{201.26}
$$

Thus $J_0=n_0$, $J_s=n_1-n_0$. H at the first 0-forbidden point gives $(n,\ell)=(n_0+1,t/2)$. For the $s\to0$ arc, use the L cut one pair before the first $s$-forbidden input: its pre-action state is $q-(3/2-\sqrt2)t<q$, its length is $J_s-1=n_1-n_0-1>0$, and its loss is $2(3/2-\sqrt2)t=\theta^2t$. Its whole prefix is uncut by first-hit minimality. This proves feasibility of (201.5) before discarding anything.

Write $d_*:=1/2+\theta^2=7/2-2\sqrt2>0$. The candidate has

$$
D\le\frac{d_*t}{6n_1}<\frac{t^2}{6},
\qquad d_*<\frac{\lambda}{2\sqrt2}<n_1t.
\tag{201.27}
$$

Any simple cycle improving it has total pair length $<15/t$, by (201.14). Its total loss therefore obeys

$$
\sum\ell<6\frac{t^2}{6}\frac{15}{t}=15t.
\tag{201.28}
$$

Retaining $0<\ell\le16t$ is consequently a proved discard rule. At $j\ge10$ the immediate $1P$ has $\ell=\theta>16t$, so only $1H$ survives there.

For every retained arc (201.20) gives $|E|<18$ and $m\le Q+1$. Using $m/n_0<16$ again,

$$
|B|<\frac{34}{2+\theta}<15,\qquad |A|<18+15\theta<25.
\tag{201.29}
$$

Use the closed integer box $|A|\le25,|B|\le15$. The conjugate of a nonzero difference $\Delta u$ has magnitude $<50+30\theta<63$, so $|\Delta u|>1/63$. For $j\ge10$,

$$
\operatorname{sgn}(\Delta m)=\operatorname{sgn}(\Delta u),\qquad
|\Delta m|>n_0/63-30t>2.
\tag{201.30}
$$

This proves stabilized positivity, first-hit order and all one-pair offsets uniformly for every $k\ge5$. No observation of a finite trend is used. Applying (201.20), (201.26), $0<d\le16$, and the exact safe-prefix tests gives the following COMPLETE P/L lists:

| Source/type | All $(A,B)$ |
| --- | --- |
| $0P$ | $(-12,5),(-7,3),(-2,1),(-9,4),(-4,2)$ |
| $0L$ | $(5,-2),(3,-1),(1,0)$ |
| $sP$ | $(-12,5),(-7,3),(-2,1),(-14,6),(-9,4),(-4,2),(-11,5),(-6,3)$ |
| $sL$ | $(5,-2),(3,-1),(1,0),(-1,1)$ |

Add $0H:(A,B,c,d)=(1,0,1,1/2)$, $sH:(-1,1,0,\sqrt2)$, and immediate $1H:(0,0,1,3/2)$. There are exactly 23 arcs.

This also exhausts equality endpoints. Every $E$ in (201.11) is an algebraic integer in $\mathbb Z[\sqrt2]$. Hence $E=3/2$ and $E=-3/2$ are impossible, since a rational algebraic integer is an integer. The only $E=0$ pair is $m=p=0$. Seed $0$ cannot reach $q$ at positive time by irrationality. A $q$ or seam contact from $s$ would require $E=3/2$, while a contact with $1-r$ requires $E=-3/2$ from $0$ or positive-time $E=0$ from $s$. None occurs. Literal seed $1$ still has its immediate physical cuts. Thus there is no missing seam-return arc at the second scale. Zero-loss cuts are excluded, and cutoff equality is retained.

### 201.5. All mixed cycles and exact comparison for every sufficiently large k

Set

$$
\rho=\frac{d_*}{\lambda}=\frac{11\sqrt2-15}{2},\qquad
h(0)=h(1)=0,\quad h(s)=\frac12-\rho=8-\frac{11\sqrt2}{2}.
\tag{201.31}
$$

Substitution into the 23 listed arcs gives the exact potential inequality

$$
d-\rho u+h(\mathrm{src})-h(\mathrm{dst})\ge0.
\tag{201.32}
$$

Exactly two arc slacks are zero: $0H$ and the last $sL$, the arcs in (201.5). Every other slack is strictly positive. For example the two zero identities are $1/2-\rho-h(s)=0$ and $\theta^2-\rho\sqrt2+h(s)=0$. All slacks are recorded as exact rational pairs in the certificate.

There are exactly 36 vertex-simple cycles: 4 self-cycles, 12 two-arc cycles and 20 three-arc cycles. For any such cycle, let $d,A,B,u,n_{\rm cyc}$ be its totals as above. Its offset sum is zero by (201.22), and $u>0$; the only zero-$u$ arc is $1H$, which is not itself a cycle. The mixed candidate has $A_*=0,B_*=1,u_*=\lambda,n_*=n_1$. Define

$$
M=d\lambda-d_*u,\qquad N=d-d_*B.
$$

The exact comparison of physical cycle rates is

$$
\begin{aligned}
\frac{dt}{6n_{\rm cyc}}\ge\frac{d_*t}{6n_1}
&\Longleftrightarrow dn_1-d_*n_{\rm cyc}\ge0\\
&\Longleftrightarrow F(z):=M+z(2\sqrt2N-M)\ge0,
\qquad z=t^2.
\end{aligned}
\tag{201.33}
$$

The last equivalence multiplies by the positive $2\sqrt2t$ and uses (201.12); it retains every physical pair. Exact enumeration checks $F(0)\ge0$ and $F(\theta^{20})\ge0$ for ALL 36 cycles. The unique zero at either endpoint is the mixed cycle (201.5). Among the 35 others,

$$
\min M=6-\frac52\sqrt2>0,\qquad
\min F(\theta^{20})=279667080-197754487\sqrt2>0.
\tag{201.34}
$$

Their norms are respectively $47/2>0$ and $1378460062>0$, with positive rational and negative irrational coefficient, proving positivity by integer-square comparison. Since $F$ is affine, (201.33) holds throughout the CLOSED interval $0\le z\le\theta^{20}$, including equality endpoints. This proves optimality for every $k\ge5$, not merely the limiting comparison. It includes every mixed two- and three-arc cycle.

### 201.6. Finite transients, physical eigenrows and the distinct limits

The independent literal enumerator evaluates both actions from each seed, continuing exactly on zero loss and otherwise recording the first strict cut. It handles every $k<5$ without assuming the stabilized lattice diagram; $k=5$ is an additional literal corroboration.

| $k$ | All first-cut arcs | Retained arcs, $\ell\le16t$ | All retained simple cycles | Optimal pairs |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 10 | 10 | 9 | 5 |
| 2 | 34 | 23 | 36 | 29 |
| 3 | 174 | 23 | 36 | 169 |
| 4 | 990 | 23 | 36 | 985 |
| 5 | 5746 | 23 | 36 | 5741 |

The mixed candidate is present at every scale, satisfies (201.27), and every retained simple cycle has rate at least its rate by exact cross multiplication. Thus (201.28) proves the same discard rule in the transient graphs. For $k=3,4,5$, the full retained literal arc set also equals the 23-arc normalized prediction, including every loss, duration and endpoint. These finite checks and the uniform proof for $k\ge5$ prove (201.3) for every $k\ge1$.

For each $k=1,\ldots,5$, the checker additionally multiplies the literal critical matrix and actual $R$ for every sign of the mixed period. The result is the exact identity

$$
F_{\mathcal P}(0,0,1)=(0,0,1)-\frac{d_*t}{3}\mathbf1,
\qquad |\mathcal P|=2Q_{2k}.
\tag{201.35}
$$

For all $k$, the same identity follows symbolically from the exact pair formulas and the return $0\to s\to0$. It concerns a fixed physical Alice word and the min-plus minimum over all whole Bob responses. Starting from the actual $L$ row $-\mathbf1\ge(0,0,1)-2\mathbf1$, monotonicity and additive equivariance propagate a bounded discrepancy through repeated periods. An initial $RL$ handles Alice start $B$, and $L$ handles every Bob start. Bounded partial periods handle every terminal horizon. The matching upper bound for the whole eleven-edge game is precisely the §200 dominance/replacement/reset argument, so no preparation, loop or axis-switch competitor is omitted.

Finally (201.12) gives, at even $j=2k$,

$$
Q_{2k}t=\frac{\lambda+\theta t^2}{2\sqrt2}
=\frac{\lambda}{2\sqrt2}(1+\theta^2t^2).
\tag{201.36}
$$

Substitution in the mixed-cycle rate $d_*t/(6Q_{2k})$ yields (201.3). The first-scale identity was proved in §201.3. The difference of the two limit constants is

$$
C_1-C_2=\frac{57\sqrt2-80}{27}>0,
\tag{201.37}
$$

since $2\cdot57^2=6498>6400=80^2$. The two subsequences tend to zero through valid field parameters $0<r<\theta$. Therefore a single quadratic coefficient does not exist. The two parities of $r=\theta^j$ nevertheless have the SAME limit; the nonconvergence requires changing the multiplier as in (201.3).

For the compact multiplier interval $a\in[1,3/2]$, the profiles $a\mapsto D(a\theta^{2k})/(a\theta^{2k})^2$ have the different limiting values $C_1,C_2$ at its two endpoints. They consequently cannot converge uniformly to a constant. This implication needs no full scale-profile classification.

### 201.7. Reproducibility, original quantifiers and attribution

The author's `finite_certificate.py` and `exact_replay.py` were copied byte for byte into the independent review directory and rerun unchanged. The resulting `certificate.json` matches the author's file byte for byte, SHA256 `fe1c65e69cca19f71485045f364bcec8f99a16cdddde58294e336369d7320873`. Its old-pin source receipt was preserved rather than edited. Separate read-only exact-blob reads at the requested shared pin confirm the same relevant base/Continuation IV hashes; all twelve pinned manuscript hashes are retained in `pinned-source-receipt.json`.

`independent_audit.py` uses its own rational $a+b\sqrt2$ arithmetic, literal-state traversal and DFS cycle enumeration. It imports no author checker or arithmetic. Its lattice method explicitly adapts the supplied proof rather than replacing that proof or its files. `independent-result.json` records every second-scale arc, exact slack, all 36 cycles and both finite-parameter endpoint expressions, finite transients, actual words and physical matrix identities. It also independently compares every supplied first-scale arc and every stored cycle quantity. `supplied-run.json` and `independent-run.json` are the compact PASS receipts. The universal completeness, discard, ordering, finite-parameter and physical transfer arguments are the proofs above; finite samples are not substituted for those quantifiers. No Lean/kernel verification is claimed.

Live reads of Meyerovitch--Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1), and the unversioned latest HTML returned identical bytes. The live abstract page lists only v1. Its displayed game preceding equation $6$ is Alice's maximum over whole $H$-walks followed by Bob's minimum over whole $G$-walks, with terminal endpoints free; the preceding prose's Bob-in-$H$ typo is not followed. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6) quantifies over arbitrary primitive graph pairs and every $\mathbb Q(\sqrt2)$-valued payoff table, asks a terminating exact-output algorithm, and separately asks field membership. This fixed-family result leaves that first arbitrary-game quantifier unresolved. Its nonconvergence is compatible with field membership of every value proved here.

The original game and question are due to Tom Meyerovitch and Aidan Young. Pinned Theory base §§2–4 owns the physical coupled matrices, assignment cap and prior loss bracket/representation obstruction; the prior base/continuation sections own the closed reset, finite cycle and duration methods. The separately approved §199 owns the sorted full-row comparison and its actual whole-path transfer; §200 owns the finite exact symmetric-family algorithm. The supplied Pell classification owns (201.2), the semiconvergent odd return, its endpoint correction and integer-basis completeness method. This independent continuation adds the complete second-multiplier comparison (201.25)–(201.35) and the consequent distinct coefficients, not a new unrestricted answer to Question 6.1. No exhaustive priority claim or publication is asserted.

## 追加锚（本行以下为增补区）

## 202. Unequal axis and sign tolls: an exact envelope attained on a cheapest axis

The comparison source is the immutable Theory pin
`932f45733072b5bcb6d5e967d68369e893883c43`, read by exact `git show SHA:path`.
The relevant base and Continuations I–IV are byte-identical to the supplied
unequal-toll proof's earlier pin `241b107f1f10c0b9ba4e1b6acd32ff4478d7e0bb`.
The original source is Meyerovitch–Young, *Rationality and computability of
the covering radius for sofic shifts*, arXiv:2603.21449v1, the displayed
whole-walk game preceding equation (6) and Question 6.1. Bob walks in G,
as in the display and payoff domain; the preceding prose's H is a typo.

### 202.1. Literal family and the exact parameter scope

Keep all physical matrices, graphs and durations of §200.1. In particular,
Bob is complete on three vertices; Alice has four critical $A\to B$ edges,
the return $R:B\to A$, and the original loop $L:A\to A$ of cost -1. In the
eleven-edge version keep the five preparation matrices and their fees
unchanged. Each physical edge has duration one; a critical or preparation
edge followed by R has duration two. Deleting only the five preparations
gives the six-edge version.

For axis $i\in\{X,Y\}$, replace h in its plus and minus critical matrices by
$-r_{i,+}$ and $-r_{i,-}$, respectively. Put $K=\mathbb Q(\sqrt2)$ in its positive embedding.
Assume

$$
\begin{gathered}
\theta\in K\setminus\mathbb Q,\quad 0<\theta<1,\quad q=1-\theta,\\
r_{i,+}\in K,\quad r_{i,+}\ge0,\qquad r_{i,-}\in K,\quad r_{i,-}>0,\\
r_* =\min(r_{X,-},r_{Y,-})<\theta,\\
\exists i_*:\quad r_{i_*,-}=r_*,\quad r_{i_*,+}\le\theta.
\end{gathered}\tag{202.1}
$$

All tolls are finite. There is no upper bound on the other axis's tolls.
The sufficient four-toll scope in the supplied sign-toll note,
$0\le r_{i,+}\le\theta$ and $0<r_{i,-}<\theta$ on both axes, is included. In particular,
setting $r_{i,+}=r_{i,-}=r_i$ proves the unequal-axis identity for every
$r_X,r_Y>0$ with $\min(r_X,r_Y)<\theta$, including an arbitrarily expensive other
axis. The original supplied theorem required both tolls below $\theta$.

**Theorem 202.1.** Under (202.1), either literal game has original offline
value

$$
V(\theta;r_{X,+},r_{X,-},r_{Y,+},r_{Y,-})=V_\theta(r_*)\in K.\tag{202.2}
$$

For every prescribed pair of starts, and with either or both starts free,
the free-terminal finite values satisfy $H_n=nV_\theta(r_*)+O_{\theta,r_*}(1)$. An exact
terminating algorithm returns the value, decides $V\ge z$ and $V=z$ for any $z\in K$,
and produces an eventually periodic physical Alice word attaining this
rate at all physical horizons. No axis-switching or nonperiodic word
improves it. The error constants can be independent of all the other
tolls in (202.1). The assignment cap remains 0, and
$-\theta/6\le V_\theta(r_*)<0$. In the eleven-edge game the actual positive-prefix
projective reachable closure at A remains exactly $[0,1]^2$. The value and
period existence proof also holds for real irrational $\theta$ and real finite
tolls satisfying the same inequalities; the algorithm assertion concerns
the exact $K$ inputs above.

### 202.2. All-word upper comparison and its physical transfer

For an actual Alice word w, the endpoint row obeys

$$
F_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad W(w)=\min_j F_w(S)_j.
$$

Prescribed Bob start j uses $S_j=0$ and other entries $+\infty$; free start uses
the zero row. Splitting a whole responding walk at its last edge proves
this recurrence. Bob is never restarted at a return or period boundary.

Form an upper comparison game by setting both plus tolls to 0 and both
minus tolls to $r_*$. Every actual physical matrix is entrywise at most its
comparison matrix: increasing a toll decreases its one coupling entry.
For the same w and each same whole Bob response, the actual score is at
most the comparison score. Taking Bob's minimum and then Alice's maximum
therefore gives $H_n^{\rm actual}\le H_n^{\rm comparison}$, for every physical n and
every start convention, with identical legal words and physical times.

The comparison game is symmetric between axes separately for each sign.
The sorted full-row proof in §§199.2,200.1 applies sign by sign: plus
uses $r=0$, where its inequalities remain weakly valid; minus uses $r=r_*$.
The optimized continuation is monotone in the full row and symmetric in
the last two coordinates. Finite-horizon induction permits advancing a
smaller coordinate. Raising the larger coordinate to 1 bounds every
square-input core word above by the boundary row $(0,x,1)$, on which

$$
\begin{aligned}
f_+(x)&=\min(x+\theta,1),&g_+(x)&=-\theta/3,\\
f_-(x)&=(\min(x,1-r_*)-q)_+,&g_-(x)&=q/3-(q-x)_+.
\end{aligned}\tag{202.3}
$$

These are exactly §200's scalar maps, although the comparison's plus
physical matrix has toll 0. Thus its scalar optimum is $V_\theta(r_*)$.

For completeness, the finite computation retains the closed uncut guards
$[0,q]$ and $[q,1-r_*]$, with jumps $\theta$ and -q. Their open forbidden band
$(1-r_*,1)$ is met uniformly within finite time by every irrational orbit:
backward translates cover the circle, and compactness gives a finite
subcover. Exact closed-interval preimage enumeration consequently reaches
an empty depth N, retaining singleton intervals and both choices at q.
At q, the literal outputs 1 and 0 remain distinct; $1-r_*$ is uncut.
Every first strict cut occurs within N pairs and lands in
$\{0,1,\theta-r_*\}$. Enumerate those finite literal arcs, recording actual gain G
and duration $D=2|w|$. The maximum $G/D$ over vertex-simple seed cycles is v.
All comparisons are exact in $K$. The adjusted loss $-g-(f-x)/3$ is zero
on the uncut guards and positive on every strict cut. Its displacement
term telescopes on cycles, so $v<0$; plus at seed 1 gives $v\ge-\theta/6$.
Centered arc gains $G-vD$ have no positive cycle. Removing cycles leaves
at most two arcs; initial and terminal incomplete pieces have uniformly
bounded length. This proves the all-scalar-word bound $\mathrm{gain}\le vD+O(1)$.
Sorted comparison transfers it to every two-coordinate core word.

The remaining physical edges have the same treatment as §200.3, now
inside the comparison game. After a return or loop the row is
$s\mathbf1+(0,x,y),\ 0\le x,y\le1$. Every preparation pair outputs coordinates at
most s-7. A minus critical pair outputs coordinates at least
$s-2q/3-r_*>s-1$. It dominates a preparation pair by at least 6 at the
same duration, and dominates L by $c=1-2q/3-r_*>q/3>0$ while taking one
extra edge. Replacing p preparation pairs and b loops gives a core word
of length $m+b$ and a row greater by at least $cb+6p$. Hence the original
payoff is at most $v(m+b)+O(1)-cb-6p\le vm+O(1)$, since $v<0$.
The first complete pair from a singular start is finite and ends in the
square with scalar at most 2; an initial R from B has minimum 0.
A final unmatched $A\to B$ edge raises the terminal minimum by at most 2.
These bounded corrections handle all physical horizons and all starts.
Consequently $H_n^{\rm actual}\le nv+O_{\theta,r_*}(1)$.

### 202.3. Matching axis, whole Bob paths, cap and reachable square

Choose $i_*$ in (202.1). On its comparison boundary the other coordinate
is 1. The actual plus update remains $\min(x+\theta,1)$, with gain $-\theta/3$,
because $1+\theta-r_{i_*,+}\ge1$, including equality $r_{i_*,+}=\theta$. Its actual minus
update is exactly (202.3) with toll $r_*$. Both preserve the parked 1.
An optimal seed cycle therefore gives a literal $i_*$-only period P and
boundary row C such that

$$
F_P^{\rm actual}(C)=C+G\mathbf1,\qquad D=|P|,\qquad G/D=v=V_\theta(r_*).\tag{202.4}
$$

Every return is included in D. If $B_P(i,j)$ is the minimum whole-period
Bob cost from i to j, (202.4) implies $B_P(i,j)\ge G+C_j-C_i$ for every i,j.
This lower bound holds for every responding path and telescopes over
periods. Equivalently, every $F_w$ on finite rows is sup-norm nonexpansive.
The actual entry L, or RL from B, produces $-\mathbf1$ from every prescribed
or free Bob start, within distance 2 of C. Repeating P changes this
comparison error by at most 2 for arbitrarily many periods. Every final
fragment has fewer than D edges of the chosen axis, whose costs are
bounded uniformly for its plus toll in $[0,\theta]$. Thus $LP^\infty$ or $RLP^\infty$ has
payoff at least $nv-O_{\theta,r_*}(1)$ at every physical horizon, against whole
Bob responses and with terminal endpoint free. This proves (202.2)
and all finite-horizon assertions without assuming boundary reachability.

For the assignment cap, the diagonal assignment sum of every critical
matrix is 0, regardless of its toll, so its minimum assignment mean is
nonpositive. For the cheapest minus edge, the five other permutation
sums, after removing the zero-sum column shifts, are
$b-a,1,1-r_*,b+1,1-r_*-a$ with $a=q,b=1$; all are positive because $r_*<\theta$.
This edge and R give an Alice cycle of assignment mean 0. Preparations
have assignment mean -10 and L has mean -1. Hence the cap is exactly 0.
Expensive critical edges may have negative assignment means; uniqueness
of their diagonal minimizing assignment is not claimed.

All preparation matrices are unchanged. With $x_j=\{j\theta\}$, the actual charged
preparation grid of (200.13) is still, at time $1+4k$,

$$
(-1-20k)\mathbf1+\frac{(-(x_a+x_b),2x_a-x_b,2x_b-x_a)}3,\qquad 0\le a,b\le k.
$$

The two indices are independent, so these phases are dense in $[0,1]^2$.
The return/loop property gives the opposite inclusion for all positive
prefixes ending at A, even with arbitrarily expensive tolls. From B
prepend R. This closure excludes a possible singular time-zero row.
It is an eleven-edge assertion; no reachable-square claim is added for
the six-edge core.

### 202.4. Actual dominance failure and an exact nonzero fixture

For $\theta=\sqrt2-1$, $r_X=3\theta/4$, $r_Y=\theta/2$ (each used for both signs), put
$e=5\theta-2=5\sqrt2-7$, so $0<e<\theta/4$. The actual eleven-edge prefix

$$
w=L(U_{Y,+}R)(U_{Y,+}R)(U_{Y,-}R)(U_{Y,+}R)(U_{Y,-}R)
$$

gives $S=(s,s,s+e)$, $s=-51-e/3$, from every Bob start. At its strict phase
$x=0<y=e$, the next plus pairs have sorted full rows

$$
\begin{aligned}
X_+R:&\quad (s-\theta/3)\mathbf1+(0,e,e+\theta/4),\\
Y_+R:&\quad (s-\theta/3)\mathbf1+(0,0,\theta/2).
\end{aligned}
$$

The smaller-coordinate choice has a larger middle entry and a strictly
smaller last entry. Full-row dominance fails on an actually reached
strictly ordered row, independently of tie conventions. The five-pair
continuation optimum also loses coordinate symmetry:

$$
\begin{gathered}
b_5(0,1)=(-11+7\sqrt2)/12,\qquad b_5(1,0)=(7-5\sqrt2)/3,\\
b_5(1,0)-b_5(0,1)=(13-9\sqrt2)/4>0.
\end{gathered}
$$

Nevertheless the upper envelope and cheaper Y axis give the exact value
$\tau=(7-5\sqrt2)/30<0$. The literal ten-edge period
$P_Y=(Y_+R)(Y_-R)(Y_+R)(Y_+R)(Y_-R)$ satisfies
$F_{P_Y}(0,1,\theta/2)=(0,1,\theta/2)+10\tau\mathbf1$. The constant-0 whole-period Bob
path has exactly cost $10\tau$. The actual row after $LP_Y^2$, at time 21, is

$$
\bigl((-5-5\sqrt2)/6,\ (11-10\sqrt2)/3,\ (13-17\sqrt2)/6\bigr),
$$

and is itself an eigenrow for $P_Y$. The genuinely two-axis period with
the same signs first on X and then on Y has duration 20 and rate
$(23-31\sqrt2)/240$, strictly smaller by $(11-3\sqrt2)/80$.

Independent rational-pair replay reconstructs all twelve seed arcs and
the exact value, reruns the supplied main checker and callable solver,
and checks both literal graph versions and all prescribed/free start
conventions against whole Bob paths. It also verifies four distinct
tolls $(\theta/8,3\theta/4,\theta,\theta/2)$ in order $(X+,X-,Y+,Y-)$, including the closed
cheapest-axis plus endpoint, and arbitrary-expensive cases $(10,7,\theta/3,\theta/2)$
and $(7,7,\theta/2,\theta/2)$. The proof supplies the universal quantifiers; these
finite checks corroborate arithmetic. No Lean/kernel verification is
asserted.

### 202.5. Attribution and the first unhandled quantifier

The whole-walk game and original question belong to Meyerovitch and
Young. Base §§2–4 supply the physical coupled family, assignment bound
and prior gap estimates. Base §§16–17,27,37, Continuation I §§63–65 and
Continuation III §§181–187 supply the closed-reset, finite-cycle and
physical-duration methods. The independent preparation grid is prior
in Continuation I §66 and Continuation IV §195. Section 199 supplies
sorted full-row comparison; §200 supplies the exact symmetric scalar
algorithm, affine diagrams and quadratic bounds; §201 owns the Pell
refinements, which transfer wherever their scalar parameter equals $r_*$.
Continuation III §193 is a distinct primitive pair with scalar rewards
and nonnegative off-diagonal increments, not this negative coupling.
The two-state exact-controller results in §§63–65 and the certified
edge-dependent clipping class in *Variable Positive Advances* §22 are
also distinct antecedents, not new methods asserted here.

The additional reduction is the unequal-toll entrywise envelope and its
matching axis, supplied in `q61-asymmetric-toll/proof.txt` and the
independently supplied `coordinator-sign-toll-proof.txt`; (202.1) makes
explicit the larger scope justified by those inequalities. This is a
repo-derived ordinary mathematical result, with no exhaustive external
priority claim.

A precise next unhandled family allows all cheapest-minus axes to have
$r_{i,+}>\theta$: the same upper comparator remains available, but the actual
boundary plus move can then be clipped by $1+\theta-r_{i,+}<1$, so this proof
does not produce its matching period. Distinct rotation angles on X
and Y likewise remove the signwise axis symmetry used above. These are
missing hypotheses of this argument, not impossibility results.
The first arbitrary-primitive-pair quantifier in Q6.1 is still beyond
this family. In particular universal field membership remains open.
Base Theorem 22.1 already excludes universal terminating exact output
in representations with decidable zero comparison, even under a
$K$-membership promise; that qualified obstruction is not restated as
an unrestricted open algorithm question. No Q6.2 conclusion is made.

### 202.6. Publication provenance and verification scope

The audited comparison above remains byte-identical at the immutable Theory pin
`fcf90aeb295cc0872ced612515756ed21bfa6052`. The author supplied the unequal-axis proof and the separate
sign-toll note; the independent review supplied this complete section and
checked the larger sufficient toll scope. The ordinary proof gives the
all-word quantifiers. Exact finite replays corroborate its arithmetic and
do not replace that proof. General Q6.1 and Q6.2 are not claimed solved.

## 追加锚（本行以下为增补区）

## 203. Unequal-axis last-cut charts and an exact all-word negative-value family

This ordinary mathematical append follows §202, whose sequential publication
must finish before this draft is appended. It is prepared against Theory commit
`932f45733072b5bcb6d5e967d68369e893883c43`, whose Continuation IV contains
§§199–201. No preceding section is revised. Meyerovitch and Young,
*Rationality and computability of the covering radius for sofic shifts*,
arXiv:2603.21449v1, supply the displayed offline game preceding equation (6)
and Question 6.1: Alice chooses a whole walk before Bob minimizes over whole
responding walks. Both terminal vertices are free.

Use the literal matrices (200.3), with local parameters
$$
 \theta_X,\theta_Y\in K\setminus\mathbb Q,\quad
 0<\theta_i<1,\quad\theta_X\ne\theta_Y,\quad
 r_i\in K,\quad0<r_i<\theta_i,\qquad K=\mathbb Q(\sqrt2).
$$
On axis i the two critical matrices have d=theta_i or theta_i-1 and h=-r_i.
Its two preparations use h=1 and subtract 10 from every entry. Retain U_I=R-10,
R and the cost -1 loop L. Thus this specifies all eleven physical edges and
all 99 costs. Removing only the five preparations gives the six-edge core.
A move followed by R has duration two; L has duration one. Initialize the
conditional Bob row at zero for free start, or with zero at the prescribed
vertex and infinity elsewhere. The native update is S'_j=min_i(S_i+M_e(i,j)).

**Theorem 203.1 (Effective uniform lifespan, exact charts and strict subcap).**
For every such input there is an effective integer B bounding all consecutive
zero-loss critical-pair words from EVERY real square row
s*1+(0,x,y), 0<=x,y<=1. After the first positive-loss pair, every later
pair-boundary iterate of that consecutive critical-pair run lies in an effective
finite union of closed K segments. The exact
chart transitions preserve the requested physical labels, singleton contacts,
native affine scalar gains and durations. An effective epsilon in K, epsilon>0,
gives a strict negative upper bound for the value. Both the six-edge and
eleven-edge values equal the critical-pair value v<0 for every prescribed or
free initial-vertex convention, with free terminals. The lifespan and physical
transfer also hold for real irrational angles and real tolls; the field
hypotheses supply the exact algorithms and K-valued loss floor.

*Proof.* Put q_i=1-theta_i. In local active/parked coordinates (x,y), let
u=min(x,y-r), a=(q-u)_+. Direct native column minima, including R, give
$$
 \begin{array}{c|c|c|c}
 &g&x'&y'\\\hline
 +&-\theta/3&\min(x+\theta,1,y+\theta-r)&y\\
 -&q/3-a&(u-q)_+&\min(1,y+a).
 \end{array}
$$
The output is (s+g)*1+(0,x',y'). For Y exchange the coordinate indices, using
its own local parameters. For the mean raw score mu=(S_0+S_1+S_2)/3 the losses are
$$
 \ell_+=(x+\theta-x')/3,\qquad
 \ell_-=(x-u+a+(y+a-1)_+)/3.
$$
They are nonnegative. Their zero sets are precisely x<=y-r with, respectively,
x<=q and x>=q. These are CLOSED guards for each requested sign. At separated
x=q both signs are uncut, with literal outputs 1 and 0. A strict cut means the
complement of the requested sign's own guard.

For one axis, scalar closed guards [0,q] and [q,1-r] with translations theta
and -q contain every uncut constant-axis run. All input circle phases avoid
the open arc (1-r,1). Its backward irrational-rotation translates cover the
circle and have a finite subcover. Exact closed-interval pullback search,
retaining singleton survivors, therefore reaches an empty depth H_i and
bounds all real-start scalar runs by H_i-1. The circle argument does not
identify literal endpoints 0 and 1 in the physical system.

An uncut step moves the smaller coordinate and leaves the other parked, so
max(x,y) cannot decrease. At a switch to axis j, the preceding move has raised
the maximum by at least r_j. Distinct switches charge distinct moves. Hence,
with r_min=min(r_X,r_Y), the safe bound
$$
 B=(1+\lfloor1/r_{\min}\rfloor)\max(H_X,H_Y)
$$
holds for all starts. Irrationality is used separately for the two axes.

Write d_i=theta_i-r_i. A strict X-plus image has x'=1 or x'=y+d_X. A strict
X-minus image has x'=0 if u<q_X; otherwise a=0 and coupling gives
x'=y+d_X-1. The corresponding Y images exchange coordinates. Thus the strict
images lie on the eight square segments
$$
 x=0,\ x=1,\ y=0,\ y=1,\quad
 x-y=d_X,\ x-y=d_X-1,\ y-x=d_Y,\ y-x=d_Y-1.
$$
Translate these segments along every closed-guard uncut suffix of length at
most B. This gives at most 8(4^(B+1)-1)/3 closed segments or singletons, and
the last strict cut of an actual word proves containment of every later core
iterate. Extra chart points are allowed; reachability is not asserted for them.

Use x(t)=a_x*t+b_x, y(t)=a_y*t+b_y with directions (1,0),(0,1),(1,1), and
canonical t=x when a_x=1, otherwise t=y. Split at source ends and the local
equalities x=q_i, y=q_i+r_i, x=y-r_i and y-x=theta_i. Keep each cut point as
a singleton and each intervening open interval. All literal minima agree at
ties. Each target parameter is sigma*t+c with sigma in {-1,0,1}; the gain is
the actual affine g above. Summing gains reconstructs the entire raw score
row. For a final unmatched edge e, use the literal one-edge terminal minimum
s+min_(i,j)((0,x(t),y(t))_i+M_e(i,j)). A start at B first processes R. This
preserves whole Bob responses, free terminals and odd horizons.

Set H=B+1. For each H-word the total continuous loss is positive on the compact
square; zero would make every step uncut. The minimum over all words and inputs
is epsilon>0. Exact affine subdivision and linear minimization over closed K
polygons compute epsilon in K. This is a BLOCK floor; individual strict losses
need not be bounded away from zero. Thus v<=-epsilon/(2H)<0.

For completeness, let A_k be the optimized free-terminal payoff of k critical
pairs from the zero row. Square normalization and monotonicity give
$$
 A_k+A_l\le A_{k+l}\le A_k+A_l+1.
$$
Superadditivity of A_k and subadditivity of A_k+1 yield a common limit 2v and
2kv-1<=A_k<=2kv. Consequently every square input satisfies W(w)<=s+2kv+1.
The fixed X-minus pair has every output coordinate at least s-1+c, where
c=1-2q_X/3-r_X>q_X/3>0. L outputs (s-1)*1. Every preparation pair has all
coordinates at most s-7, since uncharged entries are <=2, the fee is 10,
and R preserves constant upper bounds. Replacing preparations by X-minus
gains at least 6 with the same duration. Replacing L gains c and ADDS one edge.
For an A-to-A word of physical length m with b loops and p preparation pairs,
the resulting pure critical word has length m+b. Therefore
$$
 W(\mathrm{old})\le s+v(m+b)+1-cb-6p\le s+vm+1.
$$
This time-aware replacement proves the full-game upper bound. Singular-start
prefixes and unmatched terminal edges have bounded cost. For the lower bound
use L, or RL from B, followed by optimizing critical words. Native maps are
monotone, additively equivariant and sup-norm nonexpansive, so any virtual
period transfers to these actual finite rows with bounded error. This proves
the value assertions. The atlas has O(4^B) branches with O(B) field operations
per history; no polynomial bound in original input size is claimed. QED.

**Theorem 203.2 (An exact unequal-angle half-interval).** Put
$$
 \alpha=\sqrt2-1,\quad q=2-\sqrt2,\quad
 \theta_X=\alpha,\ r_X=\alpha/2,\quad\theta_Y=q,\quad q/2\le r_Y<q.
$$
Then, in both physical games and for every initial-vertex convention,
$$
 V=V_X=\tau=\frac{7-5\sqrt2}{30}>V_Y(r_Y),\qquad
 V_Y(q/2)=\frac{\sqrt2-2}{60}.
$$
This also holds as ordinary mathematics for every real r_Y in that interval.

*Proof.* It suffices first to bound all critical words at r_Y=q/2. Set rho=2tau.
Use columns c_j from the following table. Each displayed triple is divided by 30.
$$
\begin{array}{c|rrr|rrrr}
j&30c_{j0}&30c_{j1}&30c_{j2}&D_{X+}&D_{X-}&D_{Y+}&D_{Y-}\\\hline
0&0&0&0&0&1&0&2\\
1&6&-24+30\alpha&-24+15\alpha&3&7&4&1\\
2&-4+20\alpha&-19+5\alpha&-4-10\alpha&5&1&0&6\\
3&2&-28+60\alpha&-28+15\alpha&0&7&0&1\\
4&-8+20\alpha&-38+50\alpha&-8+5\alpha&0&1&0&8\\
5&-8+20\alpha&-23+35\alpha&-23+20\alpha&0&7&0&1\\
6&-8+40\alpha&-23-5\alpha&-8-20\alpha&1&0&0&1\\
7&8&-52+90\alpha&-52+75\alpha&9&1&2&1\\
8&-12+40\alpha&-27+10\alpha&-12-5\alpha&1&0&0&6\\
9&4&-56+120\alpha&-56+75\alpha&0&10&0&0\\
10&10&-80+150\alpha&-80+135\alpha&3&1&2&0
\end{array}
$$
Here D_a identifies a dominator column for the source row j. Let A_a be the
literal critical matrix followed by R, with min-plus multiplication. Direct
exact comparison gives
$$
 A_a c_j-\rho\mathbf1\le c_{D_a(j)}\quad(j=0,\ldots,10; a=X+,X-,Y+,Y-).
$$
For an explicit way to verify all comparisons, permute to local coordinates
(0,active,parked), set b=R*c, and use the following actual row minima for
beta=theta_i, r=r_i:
$$
 A_+c=-\beta/3+(b_0,\min(b_0,\beta+b_1),\min(b_2,\beta-r+b_1)),
$$
$$
 A_-c=(1-\beta)/3+
 (\min(b_0,\beta+b_1),b_1-(1-\beta),
   \min(b_2,b_1-(1-\beta)-r)).
$$
Together with the table these are 132 explicit K inequalities; all their exact
nonnegative slacks are retained in the audited certificate. No approximation
or fixed-point stopping criterion enters the comparison.

Zero is a column and every column entry is <=1/3. Hence
$$
 \min S\le\mathcal H(S):=\max_j\min_i(S_i+c_{ji})\le\min S+1/3.
$$
Native row/column duality and the domination table imply
H(F_a(S))<=rho+H(S). Telescoping bounds EVERY k-pair word by
W(w;S)<=2k*tau+min S+1/3, without a period restriction.

For the matching lower bound, direct multiplication of all ten physical
matrices gives
$$
 P=(X+R)(X-R)(X+R)(X+R)(X-R),\qquad
 F_P(0,\alpha/2,1)=(0,\alpha/2,1)+10\tau\mathbf1.
$$
Use L or RL and then this fixed physical word forever. Nonexpansiveness bounds
the discrepancy from the virtual row uniformly over all repetitions and
terminal fragments. Thus this word attains tau against whole legal Bob walks.
Theorem 203.1 separately transfers the upper bound to preparations and loops
at their actual durations.

For an independent Y-only optimum, park the other coordinate at 1. Strict cuts
reset the active coordinate to seeds z_0=0, z_1=1, z_2=q/2. The scalar closed-
guard lifespan is finite. The COMPLETE first-strict-cut arc table at r_Y=q/2
is below; every sign denotes its native Y edge followed by R, and s=sqrt(2).
$$
\begin{array}{cc|c|c|c}
u&v&\text{sign word}&\text{gain}&\text{physical duration}\\\hline
0&0&-& (2-2s)/3&2\\
0&1&++&(-4+2s)/3&4\\
0&0&+--&(8-6s)/3&6\\
0&1&+-++&(-7+4s)/3&8\\
0&2&+-+-&(-6+4s)/3&8\\
1&1&+&(-2+s)/3&2\\
1&2&-&(-1+s)/3&2\\
2&0&-&(10-7s)/6&2\\
2&1&++&(-4+2s)/3&4\\
2&2&+-&(-3+2s)/3&4
\end{array}
$$
Put lambda=(s-2)/60 and
h=(0,22/15-9s/10,26/15-6s/5). For every listed arc (u,v,g,d), exact comparison
g-lambda*d<=h_u-h_v proves the upper rate lambda. The cycle 0->2->0, with
sign word +-+-- and duration ten, has gain 10lambda. All pre-first-cut pieces
have bounded duration, so V_Y(q/2)=lambda. Comparing any finite initial row to
the parked-row process by nonexpansiveness proves this is the original Y-only
optimum. The loop extension uses the same duration-aware replacement proof,
choosing Y-minus as the replacement. Consequently
$$
 \tau-V_Y(q/2)=\frac{16-11\sqrt2}{60}>0
$$
since 256>242.

Increasing r_Y decreases exactly the literal critical Y coupling entry; every
other game matrix stays fixed. Thus H remains an upper potential, the same
X word retains its lower rate, and V_Y(r_Y)<=V_Y(q/2)<tau. This proves the
whole half-interval, with its closed lower endpoint. QED.

**Certificate scope.** For fixed X, the same eleven columns and rho, the exact
all-raw-row Bellman parameter set within 0<r_Y<theta_Y<1 is precisely
theta_Y=q, r_Y>=q/2. For the displayed table, source column zero under Y-minus
already forces theta_Y>=q, theta_Y<=q and r_Y>=q/2. Allowing any of the same
eleven columns as dominator gives the identical set, by finite exact
decomposition of the actual row-minimum inequalities above (214 angle cuts,
including all singleton cells). This is the maximal set for this unchanged H:
if w=A_a*c-rho has no componentwise dominator in the column list, S=-w gives
H_c(F_a(S))=rho and H(S)<0, contradicting the proposed Bellman inequality.
This calculation supplies no open angular neighbourhood for the unchanged
certificate and makes no claim about other potentials or values outside it.

**Decision consequences, attribution and remaining question.** For actual K
starts in the critical-pair game the pre-first-cut tree is finite. On its charts,
all maps have the form
t' in {t+c,-t+c,c}. Clearing denominators places actual parameters in
D^-1 Z[sqrt(2)]. Write Dt=i+{n*alpha}, with bounded integer track i and integer
index n. Each nonconstant map gives n'=+/-n+q_c; constant maps have fixed
indices. The prior folded rotation-word interpretation, retaining open cells
and exact cut hits, therefore decides actual core K-point reachability and
finiteness. On the finite branch, exact native cycle gain/physical-duration
optimization gives a K value and an attaining eventual period. This does not
optimize an infinite weighted graph. Constant maps can have infinite reverse
degree, so the injective reverse-boundary-witness proof cannot be copied to
them unchanged.

The full preparation orbit remains distinct from the core atlas. After L,
choose a balanced X preparation count a and a balanced Y count b independently
in 0,...,k, padding each block with U_I pairs. At physical time 1+4k the actual
row is (-1-20k)*1+c({a*theta_X},{b*theta_Y}), where
c(x,y)=(-(x+y),2x-y,2y-x)/3. The (k+1)^2 distinct rows and their union's density
give the full reachable square closure, also after prescribed-start prefixes.

The original problem belongs to Meyerovitch–Young. The base volume's Remark
4.2, Theorem 6.1 and Proposition 6.2 own the earlier dimension and line-chart
constructions; Continuation III §§182–183 own the scalar closed-guard and
finite-score decisions. The common-clock skew results retain their separate
hypotheses. Sections 199–201 supply the native pair conventions, symmetric
scalar optimization and physical transfer antecedents. The present last-cut
specialization and unequal-angle value family extend that machinery. No
exhaustive external priority claim or Lean/kernel verification is made.

The independent audit imports no supplied checker implementation and verifies
all 44 Bellman inequalities, both complete scalar reset graphs, every physical
edge of the X eigenperiod, and all 876 atoms of a 66-chart unequal-angle atlas
fixture with theta_Y=2alpha and r_X=r_Y=alpha/2. It independently proves the
fixture's first empty all-real uncut depth is nine. Supplied replays also pass.
The first remaining quantifier is exact subcap optimization, closed K-threshold
decisions and membership in K for EVERY unequal-angle/toll quadruple. Neither
universal no-mixing nor a mixed-axis improvement counterexample is established.
The base Theorem 22.1 unrestricted exact-output obstruction retains its scope;
general field membership and Question 6.2 are not resolved here.

Evidence: author proof SHA-256
82fdc84d08273e2b3cecb72175e55562732ff894262b67398c31e0c89ed8c42e;
captured-hashes.json, audit.txt, independent-check.py, independent-result.json,
and the captured native family/chart certificates in q61-mixed-angle-review.

### 203.3. Publication provenance

This append follows the exact published §202 in Theory PR #1149, merge
`c70d209a2c945b8517626b9f229553e4a3eb7e16`. All preceding manuscript bytes and append anchors are retained.
The independent audit and terminal validation are sealed in
`q61-mixed-angle-review/delivery-manifest.json`; the original author proof
and the ready append retain their recorded SHA-256 identities. Only the
display-math delimiters were converted for this publication. The ordinary
all-word proof and the exact half-interval certificate retain the scopes
stated above; general weighted Q6.1 remains unresolved.

## 追加锚（本行以下为增补区）
## 204. An exact no-mixing region with four independent parameters

This append uses the literal physical family of §203 at Theory revision
`b60c382267a0c59f46b34fef0d3574097a77049d`. It extends the sufficient
no-mixing region by allowing the certificate columns to depend on the
parameters. The eleven column templates and the raw-row potential method
are inherited from §203.2. The new assertion is the following explicit
four-parameter region and its exact scalar comparison.

**Theorem 204.1.** Write $a=\theta_X$, $u=r_X$, $b=\theta_Y$, $v=r_Y$.
Suppose
$$
 \frac{41}{100}\le a\le\frac{21}{50},\qquad
 \frac15\le u\le\frac{21}{100},\qquad
 \frac8{15}\le b\le\frac58,\qquad \frac12\le v<b.
 \tag{204.1}
$$
In both the six-edge and eleven-edge games of §203, the original offline
values, with every separately prescribed or free initial-vertex convention
and free terminals, satisfy
$$
 V=V_X=\tau=\frac{2-5a}{30},\qquad
 V_Y=\lambda=\frac{1-2b}{12},\qquad
 V_X-V_Y\ge\frac1{450}>0.
 \tag{204.2}
$$
The scalar policies $V_X,V_Y$ retain Bob's entire three-vertex graph;
only Alice's critical choices are restricted to the indicated axis.
Charged preparations and the original loop are allowed. No word mixing
the axes improves on the X-only period
$$
 P=(X_+R)(X_-R)(X_+R)(X_+R)(X_-R),\qquad |P|=10.
 \tag{204.3}
$$
More precisely, every finite-horizon optimum is $H_n=n\tau+O(1)$.
The actual word $LP^\infty$ from $A$, or $RLP^\infty$ from $B$, attains
this rate against whole offline Bob walks. The constants may be chosen
uniformly on (204.1). The proof works for real parameters; to obtain the
inputs of §203 impose its additional field hypotheses
$a,b\in\mathbb Q(\sqrt2)\setminus\mathbb Q$ and
$u,v\in\mathbb Q(\sqrt2)$.

The region has nonempty interior in all four parameters. For example,
$$
 a=\sqrt2-1,\quad u=(\sqrt2-1)/2,\quad
 b=(1+\sqrt2)/4,\quad v=1/2
$$
belongs to it, and gives
$$
 V=\frac{7-5\sqrt2}{30},\quad
 V_Y=\frac{1-\sqrt2}{24},\quad V-V_Y=\frac{23-15\sqrt2}{120}>0.
$$
This is a sufficient region, not a claim of maximality or universal
no-mixing for every unequal-angle/toll input.

### 204.1. Literal matrices and whole responding walks

Bob has vertices $0,1,2$ and all nine transitions, including loops.
For an axis with angle $t$, toll $r$, and increment $d=t$ or $t-1$, put
$$
 C(d)=\begin{pmatrix}0&\min(1,1-d)&1\\
 -\max(0,-d)&0&1\\0&-r&0\end{pmatrix},\qquad
 M_X(d)_{ij}=C(d)_{ij}+(-d,2d,-d)_j/3.
 \tag{204.4}
$$
Obtain $M_Y$ by exchanging indices $1,2$ in both rows and columns,
using $t=b,r=v$. Retain
$$
 R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad
 L_{ij}=-1.
$$
Alice has four critical edges $X_\pm,Y_\pm:A\to B$, $R:B\to A$,
and $L:A\to A$. The eleven-edge version adds four $A\to B$
preparations obtained by replacing the coupling $-r$ in (204.4) by $1$
and subtracting $10$ from every entry, and $U_I=R-10:A\to B$.
Every physical edge has duration one. Both Alice graphs are primitive,
as is Bob's complete graph. Since $0<r<t<1$ on each axis, the same
assignment calculation as §203 gives the assignment-cycle cap zero.

For a conditional Bob row $S$, the exact update and terminal score are
$$
 F_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad W(w;S)=\min_j F_w(S)_j.
 \tag{204.5}
$$
Free Bob start means $S=(0,0,0)$; a prescribed start means one zero and
two infinities. Splitting at the last physical Bob edge proves (204.5)
by induction over whole responding walks. No return or period boundary
restarts Bob. Finite-row maps are monotone, additively equivariant and
nonexpansive in the sup norm. Let $A_e=M_e\otimes R$, with min-plus
product: this abbreviation always retains duration two.

### 204.2. The all-raw-row certificate

Put $\rho=2\tau$. The entries in the next table are $30c_{ji}$.
$$
\begin{array}{c|rrr}
j&30c_{j0}&30c_{j1}&30c_{j2}\\\hline
0&0&0&0\\
1&6&-24+30a&-24+30a-30u\\
2&6+10a-10b&-24+10a+20b-30v&-24+10a+20b\\
3&2&-28+60a&-28+30a-30u\\
4&2+10a-10b&-28+40a-30u+20b-30v&-28+40a-30u+20b\\
5&2+10a-10b&-28+40a+20b-30v&-28+40a-30u+20b-30v\\
6&12+20a-20b&-48+20a+40b-30v&-48+20a+40b\\
7&8&-52+90a&-52+90a-30u\\
8&8+20a-20b&-52+50a-30u+40b-30v&-52+50a-30u+40b\\
9&4&-56+120a&-56+90a-30u\\
10&10&-80+150a&-80+150a-30u
\end{array}
\tag{204.6}
$$
The dominator table, ordered $X_+,X_-,Y_+,Y_-$, is
$$
\begin{array}{c|rrrr}
j&D_{X+}&D_{X-}&D_{Y+}&D_{Y-}\\\hline
0&0&1&0&2\\1&3&10&4&6\\2&1&10&0&6\\3&0&7&4&6\\
4&0&10&0&8\\5&3&10&0&6\\6&1&10&0&6\\7&9&10&2&6\\
8&1&10&0&6\\9&0&10&2&6\\10&9&10&2&6
\end{array}
\tag{204.7}
$$
For every source coordinate $i$, choose one whole-pair Bob path
$i\to k\to l$. In the following literal table each entry is the three
two-digit pairs $kl$, ordered by $i=0,1,2$; its four columns have the
same action order as (204.7).

```text
j    X+         X-         Y+         Y-
0    00/00/00   00/00/10   00/00/00   00/20/00
1    00/11/22   11/11/11   00/22/22   22/22/22
2    00/11/11   11/11/11   00/11/00   00/22/22
3    00/00/22   00/11/11   00/22/22   22/22/22
4    00/11/11   11/11/11   00/11/00   00/22/22
5    00/11/22   11/11/11   00/22/22   22/22/22
6    01/11/11   11/11/11   01/11/01   01/22/22
7    00/11/22   11/11/11   00/22/22   22/22/22
8    01/11/11   11/11/11   01/11/01   01/22/22
9    00/00/22   00/11/11   00/22/22   22/22/22
10   02/11/22   11/11/11   02/22/22   22/22/22
```

Close $v<b$ to $v\le b$. This polytope has the sixteen vertices obtained
by taking endpoint values of $a,u,b$ in (204.1) and $v=1/2$ or $v=b$.
For the specified paths, each of the 132 affine expressions
$$
 \rho+c_{D_e(j),i}-M_e(i,k)-R(k,l)-c_{jl}
 \tag{204.8}
$$
is nonnegative at every vertex, and hence throughout the polytope.
Every nonidentically-zero expression is at least $1/150$. The same
vertex check gives $c_{ji}\le1/3$. Thus
$$
 A_e\otimes c_j\le\rho\mathbf1+c_{D_e(j)}.
$$
The chosen path need not remain minimizing: an actual minimum is at most
its cost. This is an affine path certificate, not the invalid inference
that a concave minimum's upper bound follows from its vertex values.

Define $\mathcal H(S)=\max_j\min_i(S_i+c_{ji})$. Since $c_0=0$,
$$
 \min S\le\mathcal H(S)\le\min S+1/3,
 \qquad\mathcal H(F_{eR}(S))\le\rho+\mathcal H(S).
$$
The last inequality follows from row/column duality and (204.8).
Consequently every $k$-pair word, with arbitrary signs and axes, obeys
$$
 W(w;S)\le k\rho+\min S+1/3.
 \tag{204.9}
$$
This proves the unrestricted word quantifier, with no period-length,
switch-count or reachable-state cutoff.

### 204.3. Physical attainment and the duration-aware transfer

For $C=(0,a-u,1)$, multiplication of the ten physical matrices gives
$$
 F_P(C)=C+10\tau\mathbf1.
 \tag{204.10}
$$
At the pair boundaries the active coordinate is, successively,
$a-u,2a-u,3a-u-1,4a-u-1,5a-u-1,a-u$; the other coordinate stays at $1$.
The pair gains are $-a/3,(1-a)/3,-a/3,-a/3,(1-a)/3$.
The final minus retains its actual coupling cut. The replay below proves
this identity parametrically at every physical edge by a specified affine
minimizer and inequalities against all competitors.

If $B_P(i,j)$ is the minimum whole-period Bob cost, (204.10) implies
$B_P(i,j)\ge10\tau+C_j-C_i$ for every $i,j$. This inequality
telescopes along every whole Bob walk. Independently, nonexpansiveness
transfers the exact eigenrow to every actual finite starting row with
bounded error for all repetitions. From any prescribed Bob start, $L$
from $A$, or $RL$ from $B$, gives the constant row $-\mathbf1$.
Final incomplete periods have bounded length and cost. This proves
attainment at every physical horizon.

Every positive prefix ending at $A$ has row $s\mathbf1+(0,x,y)$ with
$0\le x,y\le1$, because it ends in $R$ or $L$. Every charged
preparation pair has all output coordinates at most $s-7$, while the
actual $X_-R$ pair has all coordinates at least $s-2(1-a)/3-u$.
Replacing a preparation pair by this critical pair therefore gains at
least $6$ at the same duration. Replacing $L$, whose output is
$(s-1)\mathbf1$, gains at least
$$
 c=1-2(1-a)/3-u\ge119/300>0
$$
and adds one physical edge. Successive substitutions propagate their
improvements by monotonicity and additive equivariance. An $A$-to-$A$
word of duration $m$, with $B$ loops and $Q$ preparation pairs, becomes
a pure critical word of duration $m+B$, so (204.9) gives
$$
 W(\mathrm{old};S)\le s+\tau(m+B)+1/3-cB-6Q
 \le s+\tau m+1/3,
 \tag{204.11}
$$
using $\tau<0$. A singular prescribed-start row becomes finite after
the first complete pair or initial $R/L$. There are only finitely many
such bounded prefixes. An unmatched final $A\to B$ edge changes the
terminal minimum by a uniformly bounded amount. Equations
(204.9)–(204.11) prove the full-game and all-start assertions, including
the original one-edge duration of $L$.

### 204.4. The exact Y-only value

Raising the parked X coordinate to $1$ increases a square raw row
componentwise, so monotonicity bounds every Y-only word by its scalar
boundary comparison. On $(0,1,z)$ write $q=1-b$ and $s=b-v$. The maps are
$$
 +:\quad z'=\min(z+b,1),\quad g=-b/3;
 \qquad
 -:\quad z'=\max(0,\min(z,1-v)-q),\quad g=q/3-(q-z)_+.
$$
Strict cuts reset to $0,1,s$. Here
$0<s\le b-1/2\le1/8<q$, and $b>1-v$. From $0$ or $s$, plus is
uncut and its output exceeds both $q$ and $1-v$, so either next sign
cuts. Minus from these seeds cuts immediately. Both signs from $1$
cut immediately. Thus the complete first-strict-cut graph is
$$
\begin{array}{cc|c|r|c|c}
\mathrm{src}&\mathrm{dst}&w&D&G&
 \lambda D+h(\mathrm{src})-h(\mathrm{dst})-G\\\hline
0&0&-&2&-2q/3&5/6-b\\
0&1&++&4&-2b/3&1/6\\
0&s&+-&4&(1-2b)/3&0\\
1&1&+&2&-b/3&1/6\\
1&s&-&2&q/3&0\\
s&0&-&2&s-2q/3&v+5/6-2b\\
s&1&++&4&-2b/3&1/6\\
s&s&+-&4&(1-2b)/3&0
\end{array}
\tag{204.12}
$$
Here $h(0)=h(s)=0$, $h(1)=1/6$, and $D$ is physical duration.
All slacks are nonnegative. At any real input, an uncut minus reaches
$[0,s]$, and an ensuing uncut plus leaves both uncut guards; an uncut
plus already leaves both guards. There are at most two consecutive
uncut steps. Therefore the initial and unfinished pieces are bounded,
and telescoping (204.12) gives the upper rate $\lambda$.

The four-edge period $Q=(Y_+R)(Y_-R)$ has the physical eigenrow
$$
 F_Q(0,1,b-v)=(0,1,b-v)+4\lambda\mathbf1.
$$
Its edgewise equality is checked below. Nonexpansiveness and $L/RL$
give attainment from every start. The same preparation/loop replacement
works with $Y_-R$, because $1-2q/3-v>q/3>0$. Thus $V_Y=\lambda$
even with preparations and loops. Finally
$-1/300\le\tau\le-1/600$ and $\lambda\le-1/180$, giving the
gap $1/450$ in (204.2).

### 204.5. Portable exact replay and source comparison

Save the following complete block as `q61_204_replay.py` and run
`python3 -B q61_204_replay.py` with assertions enabled. It needs only
the standard library and the mathematical data printed here. Affine
vectors have order $(1,a,u,b,v)$. Every Bellman witness is a literal
entry of the path table above. Each eigenperiod branch is chosen at
one rational interior point, then proved on the whole polytope by
affine equality and all-vertex inequalities; no sampled trajectory
is used as proof.

```python
from fractions import Fraction as F
from itertools import product
assert __debug__, 'Assertions must be enabled'
Z=(F(0),)*5
def K(x): return (F(x),)+Z[1:]
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def mul(x,t): return tuple(a*F(t) for a in x)
def sub(x,y): return add(x,mul(y,-1))
def val(x,p): return x[0]+sum(a*b for a,b in zip(x[1:],p))
a,u,b,v=[tuple(F(j==i+1) for j in range(5)) for i in range(4)]
one=K(1)
vertices=[(aa,uu,bb,vv)
 for aa,uu,bb in product(map(F,['41/100','21/50']),
                         map(F,['1/5','21/100']),map(F,['8/15','5/8']))
 for vv in (F(1,2),bb)]
def nn(x): assert all(val(x,p)>=0 for p in vertices), x
R=[[K(x) for x in r] for r in ((0,1,1),(0,0,1),(0,1,0))]
def native(t,r,sign,axis):
 d=t if sign==0 else sub(t,one)
 aa=Z if sign==0 else mul(d,-1)
 bb=sub(one,d) if sign==0 else one
 shifts=[mul(d,F(-1,3)),mul(d,F(2,3)),mul(d,F(-1,3))]
 C=[[Z,bb,one],[mul(aa,-1),Z,one],[Z,mul(r,-1),Z]]
 M=[[add(C[i][j],shifts[j]) for j in range(3)] for i in range(3)]
 ix=(0,1,2) if axis==0 else (0,2,1)
 return [[M[i][j] for j in ix] for i in ix]
M=[native(a,u,0,0),native(a,u,1,0),native(b,v,0,1),native(b,v,1,1)]
C=[
 [[0,0,0,0,0]]*3,
 [[6,0,0,0,0],[-24,30,0,0,0],[-24,30,-30,0,0]],
 [[6,10,0,-10,0],[-24,10,0,20,-30],[-24,10,0,20,0]],
 [[2,0,0,0,0],[-28,60,0,0,0],[-28,30,-30,0,0]],
 [[2,10,0,-10,0],[-28,40,-30,20,-30],[-28,40,-30,20,0]],
 [[2,10,0,-10,0],[-28,40,0,20,-30],[-28,40,-30,20,-30]],
 [[12,20,0,-20,0],[-48,20,0,40,-30],[-48,20,0,40,0]],
 [[8,0,0,0,0],[-52,90,0,0,0],[-52,90,-30,0,0]],
 [[8,20,0,-20,0],[-52,50,-30,40,-30],[-52,50,-30,40,0]],
 [[4,0,0,0,0],[-56,120,0,0,0],[-56,90,-30,0,0]],
 [[10,0,0,0,0],[-80,150,0,0,0],[-80,150,-30,0,0]]]
C=[[tuple(F(z,30) for z in x) for x in c] for c in C]
D=[[0,1,0,2],[3,10,4,6],[1,10,0,6],[0,7,4,6],
   [0,10,0,8],[3,10,0,6],[1,10,0,6],[9,10,2,6],
   [1,10,0,6],[0,10,2,6],[9,10,2,6]]
paths='''00/00/00 00/00/10 00/00/00 00/20/00
00/11/22 11/11/11 00/22/22 22/22/22
00/11/11 11/11/11 00/11/00 00/22/22
00/00/22 00/11/11 00/22/22 22/22/22
00/11/11 11/11/11 00/11/00 00/22/22
00/11/22 11/11/11 00/22/22 22/22/22
01/11/11 11/11/11 01/11/01 01/22/22
00/11/22 11/11/11 00/22/22 22/22/22
01/11/11 11/11/11 01/11/01 01/22/22
00/00/22 00/11/11 00/22/22 22/22/22
02/11/22 11/11/11 02/22/22 22/22/22'''
paths=[line.split() for line in paths.splitlines()]
rho=mul(sub(K(2),mul(a,5)),F(1,15)); vx=mul(rho,F(1,2))
vy=mul(sub(one,mul(b,2)),F(1,12))
assert len(C)==len(D)==len(paths)==11 and C[0]==[Z]*3
slacks=[]
for j in range(11):
 for x in C[j]: nn(sub(K(F(1,3)),x))
 for e in range(4):
  for i,kl in enumerate(paths[j][e].split('/')):
   k,l=map(int,kl)
   slack=sub(add(rho,C[D[j][e]][i]),add(add(M[e][i][k],R[k][l]),C[j][l]))
   nn(slack); slacks.append(slack)
assert len(slacks)==132
assert min(val(s,p) for s in slacks if s!=Z for p in vertices)==F(1,150)
center=tuple(map(F,['207/500','207/1000','3/5','11/20']))
def eigen(initial,labels,gain):
 row=initial
 for label in labels:
  mat=R if label=='R' else M[label]
  out=[]
  for j in range(3):
   candidates=[add(row[i],mat[i][j]) for i in range(3)]
   branch=min(candidates,key=lambda x:val(x,center))
   for x in candidates: nn(sub(x,branch))
   out.append(branch)
  row=out
 assert row==[add(x,gain) for x in initial]
eigen([Z,sub(a,u),one],[0,'R',1,'R',0,'R',0,'R',1,'R'],mul(vx,10))
eigen([Z,one,sub(b,v)],[2,'R',3,'R'],mul(vy,4))
q=sub(one,b); seed=sub(b,v); h=[Z,K(F(1,6)),Z]
arcs=[(0,0,mul(q,F(-2,3)),2),(0,1,mul(b,F(-2,3)),4),
 (0,2,mul(sub(one,mul(b,2)),F(1,3)),4),(1,1,mul(b,F(-1,3)),2),
 (1,2,mul(q,F(1,3)),2),(2,0,sub(seed,mul(q,F(2,3))),2),
 (2,1,mul(b,F(-2,3)),4),(2,2,mul(sub(one,mul(b,2)),F(1,3)),4)]
for src,dst,g,duration in arcs: nn(sub(add(mul(vy,duration),sub(h[src],h[dst])),g))
nn(sub(sub(vx,vy),K(F(1,450))))
assert all(val(vx,p)<0 for p in vertices)
print('PASS: 2112 exact Bellman vertex checks; minimum nonzero slack 1/150')
print('PASS: 14 native eigenperiod edges, 8 Y arcs, strict gap >= 1/450')
```

Independent recheck on 11 December 2026 ran the supplied frozen checker,
regenerated and compared all 44 path/slack entries, and ran this portable
checker. The supplied frozen certificate has SHA-256
`1a75cf7e67baf4ba7d039e01e8a6cd4c30593e94cead6a0e61b0e679c7f71950`;
the supplied checker has SHA-256
`51386d78def5a9fb6456803921162250a1e850dfa7959aecd23163a58a7834bc`.
These external files are not needed by the embedded replay.

The immutable comparison read exact blobs at the stated pin from
`/Users/macstudio/omega/trureturing-source-theories`, rather than its
different checked-out HEAD. The base volume SHA-256 is
`70ea8b7ef25bdcb8397f6a369b430d0ef380583718a09582b3857ba3666f91e9`;
Continuation III is
`70437ac4e5a2fc19b43e9c09c58900d248a3a5b734370776d6f3b52df7fff419`;
Continuation IV is
`26a7b361b080fc067f531a30a81a417f641c302d28cf0afea1d52c2fe1badfb0`.
Section 202 requires a common angle; §203.2 fixes the complementary-angle
slice. Its unchanged potential has no open angular chamber. The present
parameter-dependent columns certify (204.1), including the different
quadratic Y angle above. No preceding source statement is changed.

Meyerovitch and Young, arXiv:2603.21449v1, own the original problem.
The captured original HTML (SHA-256
`584c699f38874f3bb2ee38ae7ee13a51c831685f994fbf3894b3280362f28543`)
was independently checked at the displayed finite game preceding (6)
and Question 6.1. Its displayed order is max over whole Alice walks,
then min over whole Bob walks; that definition resolves the adjacent
prose's graph-name typo. The primitive graphs, native durations,
conditional starts and free terminals here preserve that definition.
The base volume and §§182–183, 199–203 supply the raw-row, closed-reset
and duration-aware antecedents. This is an ordinary mathematical proof
with exact rational verification, not Lean/kernel verification or an
exhaustive external priority claim. Exact optimization for every
unequal-angle/toll input, a profitable mixed-axis example elsewhere,
and general field membership in Q6.1 remain unresolved.

### 204.6. Origin and publication verification

The continuation author supplied the four-parameter construction and
parameter-dependent certificate; a separate reviewer independently
checked its original physical game, source comparisons, all-word proof,
literal path entries and exact replay, and prepared this publication
appendix. The Theory writer also ran the portable code printed in §204.5:
all 2,112 exact Bellman vertex checks, 14 native eigenperiod edges and
eight Y arcs passed, with minimum nonzero slack $1/150$ and gap
at least $1/450$. The bound follows from the full affine certificates
and analytic transfer, without a finite-word cutoff.
Writing and scoped intake use the repository's `theory-volume-template`
and `codex-theory-ingest` skills. The unresolved quantifiers listed in
§204.5 and the absence of Lean/kernel acceptance are retained.

## 追加锚（本行以下为增补区）

## 205. Exact K-valued no-mixing on an upper-angle toll cone

This independent addition follows §204 and preserves all preceding bytes.
Its source pin is `d00cec0879dbe482e6c63557eb7d136fc5bd4f9a`.
Use the literal unequal-axis games of §§203–204 and
$K=\mathbb Q(\sqrt2)$. Meyerovitch and Young, *Rationality and computability
of the covering radius for sofic shifts*, arXiv:2603.21449v1, supply the
original game and Question 6.1. Alice chooses a whole physical walk before
Bob minimizes over whole responding walks; both terminal vertices are free.
The prescribed-start statements below strengthen these original free-start
semantics without replacing them.

**Theorem 205.1 (Upper-angle cone and axis-frequency certificate).**
Write $a=\theta_X,u=r_X,b=\theta_Y,v=r_Y$. On each axis assume
$$
 \frac12\le\theta_i<\frac56,\qquad
 2\theta_i-\frac56\le r_i<\theta_i.
 \tag{205.1}
$$
For the literal inputs impose additionally $a,b\in K\setminus\mathbb Q$,
$a\ne b$, and $u,v\in K$. In both the six-edge and eleven-edge games,
for every separately prescribed or free Alice/Bob start and free terminals,
$$
 V_X=\frac{1-2a}{12},\qquad V_Y=\frac{1-2b}{12},\qquad
 V=\max(V_X,V_Y)=\frac{1-2\min(a,b)}{12}\in K.
 \tag{205.2}
$$
Here a scalar restriction restricts only Alice's critical choices to its
axis; Bob keeps his entire graph, and all original charged preparations
and the loop remain allowed. The proof works throughout the real region
(205.1), including equal angles as an auxiliary extension.

The smaller-angle axis $h$ attains the value with the four-physical-edge
period $Q_h=(h_+R)(h_-R)$. The actual words $LQ_h^\infty$ from $A$ and
$RLQ_h^\infty$ from $B$ attain this rate. Every corresponding finite-horizon
optimum satisfies
$$
 nV-5\le H_n\le nV+7,
 \tag{205.3}
$$
uniformly on (205.1); the same bounds hold for the scalar restrictions
with $V$ replaced by $V_i$. More strongly, for every finite raw Bob row
$S$ and every critical-pair word $w$ with $k_X,k_Y$ pairs of the two axes,
$$
 W(w;S)\le 2k_XV_X+2k_YV_Y+\min S+\frac13.
 \tag{205.4}
$$
Signs, ordering, switches, length and terminal Bob vertex are unrestricted.
For unequal angles an asymptotically optimal full physical word has zero
density of critical pairs on the larger-angle axis, loops and preparations.
Sparse mixtures may still attain the value.

This region has interior in all four independent parameters. It is disjoint
from (204.1), which has one angle below $1/2$, and uses a four-edge period
instead of that region's ten-edge period. No maximality, universal
no-mixing theorem or general Q6.1 resolution is asserted.

### 205.1. Literal physical matrices and offline controls

Bob's vertices are $0,1,2$, with all nine directed edges including loops.
For an X critical edge use its own $t,r$, set $d=t$ or $t-1$, and put
$$
 C(d)=\begin{pmatrix}0&\min(1,1-d)&1\\
 -\max(0,-d)&0&1\\0&-r&0\end{pmatrix},\qquad
 M_X(d)_{ij}=C(d)_{ij}+(-d,2d,-d)_j/3.
 \tag{205.5}
$$
For Y use its parameters and exchange indices $1,2$ in both rows and
columns. Retain
$$
 R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
$$
Alice's critical edges go $A\to B$, $R$ goes $B\to A$, and $L$ goes
$A\to A$. The eleven-edge game adds the four preparations obtained by
replacing the coupling $-r$ by $1$ and subtracting $10$ from every entry,
and $U_I=R-10:A\to B$. The six-edge game removes only these five edges.
Every physical edge has duration one. Every nonfinal $A\to B$ edge has
its compulsory return $R$. Alice's adjacency matrices are
$\left(\begin{smallmatrix}1&4\\1&0\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$; their squares
are positive. Both Alice graphs and Bob's graph are primitive.

Initialize $S=(0,0,0)$ for free Bob start, or one zero and two infinities
for a prescribed start. The exact updates and terminal score are
$$
 F_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad W(w;S)=\min_j F_w(S)_j.
 \tag{205.6}
$$
Splitting a whole Bob walk at its last edge proves this recursion.
Alice's maximization remains outside Bob's whole-walk minimum, as in the
display preceding equation (6) of the original v1 paper. No return,
replacement or period boundary restarts Bob. On finite rows the maps are
monotone and additively equivariant. Write $A_e=M_e\otimes R$, always
retaining its physical duration two. For a column $c$,
$$
 (A_ec)_i=\min_{k,l}(M_e(i,k)+R(k,l)+c_l).
 \tag{205.7}
$$

### 205.2. Five affine columns and sixty whole-pair paths

Put $\rho_X=(1-2a)/6=2V_X$, $\rho_Y=(1-2b)/6=2V_Y$, and
$$
 E_X=u+5/6-2a,\quad E_Y=v+5/6-2b,\quad
 F_X=5/6-a,\quad F_Y=5/6-b,\quad
 C_X=b-a+u,\quad C_Y=a-b+v.
$$
The certificate columns are
$$
\begin{aligned}
 c_0&=(0,0,0),\\
 c_1&=(1/6,a-5/6,a-u-5/6),\\
 c_2&=(1/6,b-v-5/6,b-5/6),\\
 c_3&=(1/3,2a-5/3,2a-u-5/3),\\
 c_4&=(1/3,2b-v-5/3,2b-5/3).
\end{aligned}
 \tag{205.8}
$$
Every entry is at most $1/3$. We claim the twenty componentwise inequalities
$$
 A_ec_j\le\rho_{\operatorname{axis}(e)}\mathbf1+c_{D_e(j)}.
 \tag{205.9}
$$
The dominator table and fixed literal paths are as follows. In a path code
$kl$, source $i$ traverses $i\to k$ on the critical edge and $k\to l$ on
$R$. Each cell lists the paths for sources $0,1,2$ in that order.

```text
j        D_X+ D_X- D_Y+ D_Y-
0          0    1    0    2
1          0    3    0    4
2          0    3    0    4
3          0    3    0    4
4          0    3    0    4

j        X+          X-          Y+          Y-
0     00/00/00    00/00/10    00/00/00    00/20/00
1     00/00/00    00/11/11    00/00/00    00/22/22
2     00/00/00    00/11/11    00/00/00    00/22/22
3     02/02/02    02/11/11    02/02/02    02/22/22
4     01/01/01    01/11/11    01/01/01    01/22/22
```

For each fixed path its affine slack is
$$
 s_{jei}=\rho_{\operatorname{axis}(e)}+(c_{D_e(j)})_i
            -M_e(i,k)-R(k,l)-(c_j)_l.
 \tag{205.10}
$$
Writing $T(x)=(x,x,x)$, direct substitution gives every slack:

```text
j       X+           X-                Y+           Y-
0     T(1/6)        T(0)              T(1/6)        T(0)
1     T(0)          T(0)              T(0)          (0,C_X,C_X)
2     T(0)          (0,C_Y,C_Y)       T(0)          T(0)
3     T(E_X)        (E_X,F_X,F_X)     T(E_X)        (E_X,E_X+b,E_X+b)
4     T(E_Y)        (E_Y,E_Y+a,E_Y+a) T(E_Y)        (E_Y,F_Y,F_Y)
```

The cone gives $E_X,E_Y,F_X,F_Y\ge0$, and
$C_X=E_X+a+b-5/6\ge1/6$, $C_Y=E_Y+a+b-5/6\ge1/6$.
All sixty slacks are nonnegative. The native minimum (205.7) is at most
each specified whole-pair cost, proving (205.9) throughout the real cone.
The paths need not minimize throughout that cone.

### 205.3. All-word and complete scalar upper certificates

For a finite row put $H(S)=\max_{0\le j\le4}\min_i(S_i+(c_j)_i)$.
The zero column and the entry bound imply
$\min S\le H(S)\le\min S+1/3$. Row/column duality and (205.9) give
$$
\begin{aligned}
 H(F_{eR}(S))
 &=\max_j\min_i(S_i+(A_ec_j)_i)\\
 &\le\rho_{\operatorname{axis}(e)}
        +\max_j\min_i(S_i+(c_{D_e(j)})_i)\\
 &\le\rho_{\operatorname{axis}(e)}+H(S).
\end{aligned}
 \tag{205.11}
$$
Iteration proves (205.4), with the sum of the actual axis rates and just
one boundary allowance. This has no finite-word cutoff or reachability
assumption. The columns $\{c_0,c_1,c_3\}$ are closed under the two X
dominators; $\{c_0,c_2,c_4\}$ are closed under the Y dominators. Each
subset therefore supplies its own complete scalar upper certificate at
the same physical parameters, costs and endpoints.

### 205.4. Matching four-edge physical periods

In local coordinates $(0,\mathrm{active},\mathrm{parked})$ set
$C=(0,t-r,1)$, $z=2t-r$, and $G=(1-2t)/3$. Direct native column minima give
$$
 C\xrightarrow{M_+}(0,z,1)-t\mathbf1/3
 \xrightarrow{R}(0,z,1)-t\mathbf1/3
 \xrightarrow{M_-}C+G\mathbf1
 \xrightarrow{R}C+G\mathbf1.
 \tag{205.12}
$$
Indeed $0\le t-r\le1$, $0\le z\le5/6<1$,
$z\ge1-r$ because $2t\ge1$, and $z\ge1-t$ because
$3t-r-1\ge2t-1\ge0$. Attaining predecessor triples at the four edges
are $(0,1,0),(0,1,0),(0,2,0),(0,1,0)$; all competing predecessors satisfy
the corresponding inequalities, including ties. Exchange $1,2$ for Y.
Thus $F_{Q_h}(C_h)=C_h+4V_h\mathbf1$, where
$C_X=(0,a-u,1)$ and $C_Y=(0,1,b-v)$ here denote eigenrows, distinct from
the cross slacks in §205.2.

If $B_{Q_h}(p,q)$ is the minimum cost of a whole four-edge Bob response,
the eigenrow equality implies, for every $p,q$,
$$
 B_{Q_h}(p,q)\ge4V_h+(C_h)_q-(C_h)_p.
 \tag{205.13}
$$
These inequalities telescope across periods without resetting intermediate
Bob vertices. For every Bob start, $L$ from $A$, or $RL$ from $B$, gives
exactly $(-1,-1,-1)$. Since $0\le C_h\le1$, this row is at least
$C_h-2\mathbf1$. After $k$ periods the row is at least
$C_h+(4kV_h-2)\mathbf1$. At most three further physical edges remain;
critical entries are at least $-1$ and $R$ entries are nonnegative, so
the remainder costs at most three. Since $V_h\le0$ and the prefix has
length one or two, the score is at least $nV_h-5$ at every horizon.
The one-edge prefix from $B$ is $R$ itself, with score zero.

### 205.5. Charged preparations, loops and duration transfer

After every positive prefix ending at $A$, even from a singular prescribed
Bob start, the row has the form $s\mathbf1+(0,x,y)$ with $0\le x,y\le1$.
For $R$, the zeroth output is the input minimum and the other outputs lie
between that minimum and it plus one; $L$ gives a constant row.

Choose a replacement axis with parameters $t,r$ and put
$$
 c=1-2(1-t)/3-r\ge(1-t)/3\ge1/18.
 \tag{205.14}
$$
Every critical-minus entry is at least $-2(1-t)/3-r$; hence its actual
two-edge pair has each output at least $s-1+c$. Replacing the one-edge
loop, whose output is $(s-1)\mathbf1$, gains at least $c$ componentwise
and adds one physical edge. Each charged preparation entry is at most
$-8$, so its pair output on the square row is at most $(s-7)\mathbf1$.
Replacing any such pair by the chosen critical-minus pair gains at least
$6$ in every component at the same physical duration two. Every entry's
original fee $-10$ is retained in this comparison.

For an $A$-to-$A$ word of duration $m$ containing $B$ loops and $P$
preparation pairs, perform these replacements successively. Every block
ends at $A$, so the square-row condition remains valid. Monotonicity and
additive equivariance accumulate the gains: the resulting pure critical
word has duration $m+B$ and dominates the original output by $cB+6P$.
Choose the smaller-angle axis $h$ and let $\tau=V_h$. By (205.4),
$$
 W(\mathrm{old};S)\le s+\tau m+1/3-(c-\tau)B-6P
                 \le s+\tau m+1/3.
 \tag{205.15}
$$
For a scalar restriction choose its own axis and its three-column upper
certificate; the same transfer holds with $\tau=V_i$, while all five
original preparations remain available.

If $a<b$ and the original word has $N_Y$ Y critical pairs, replacements
on X preserve that count. The stronger axis-frequency bound gives
$$
 W(\mathrm{old};S)\le s+V_Xm+1/3
       -(b-a)N_Y/3-(c-V_X)B-6P.
 \tag{205.16}
$$
All three penalties are strictly positive per counted block for fixed
unequal angles. Exchange X,Y if $b<a$.

### 205.6. Original starts, free endpoints and uniform constants

Every physical entry lies in $[-11,2]$ even on the closed cone.
From Alice start $B$, remove the initial $R$; from start $A$, remove
the first complete $A$-to-$A$ block, either $L$ or an edge followed by
$R$. This prefix has length $\ell\le2$, produces a finite square row,
and has $s\le4$, uniformly for every Bob start. A word too short for
this block has length one and score at most two. Remove also a possible
last unmatched $A\to B$ edge of length $d\le1$. Its addition increases
an upper bound on the terminal minimum by at most two: choose a minimal
input component, then any of its outgoing edges, all costing at most two.
The intervening word obeys (205.15). Since $-1/18\le\tau\le0$,
$$
 W(w)\le4+\tau(n-\ell-d)+1/3+2
       \le n\tau+6+1/3+3/18<n\tau+7.
 \tag{205.17}
$$
The short cases also satisfy this bound. The same argument applies to
each scalar restriction. Taking maxima over whole Alice words and minima
over the allowed Bob starts preserves these uniform inequalities; taking
either start free preserves them as well. Together with §205.4 this proves
(205.2)–(205.3) for the original offline finite game, including odd horizons.
Only bounded prefix/suffix pieces were removed, so (205.16) retains a
uniformly bounded boundary term for arbitrary starts and free terminals.
Any positive asymptotic physical density of its penalized types would
therefore contradict attainment of $V_X$. This proves the density assertion.

### 205.7. Literal unequal-axis K fixture

Take
$$
 a=\sqrt2/2,\quad u=3/5,\qquad
 b=1/2+\sqrt2/5,\quad v=3/4.
$$
Both angles are irrational, distinct elements of $K$, and the fixture
satisfies all cone inequalities strictly. Exact ordered arithmetic gives
$$
 V=V_X=(1-\sqrt2)/12,\qquad V_Y=-\sqrt2/30,\qquad
 V_X-V_Y=(5-3\sqrt2)/60>0.
$$
The last sign follows from $25>18$. The attained physical period is
$X_+RX_-R$. Both scalar values use these exact same four parameters.

### 205.8. Portable replay, independent review and provenance

The unmodified author [proof](../../../replay/q61-205/proof.txt) and
[exact checker](../../../replay/q61-205/check_certificate.py) are preserved
as portable source artifacts. From the repository root run
`python3 -B replay/q61-205/check_certificate.py` with assertions enabled.
The checker requires only the Python standard library, imports no prior
checker or derivation, writes no files and uses no floating arithmetic.
Its SHA-256 is
`84288443720bf444b8baf37a90ad61887ff919abd79d8a97858bb00d7a9355a9`;
the exact author proof SHA-256 is
`39686c2d49a609fe6dc5e70d961b05684438b49928409c50dfa1810a0b508cc8`.
The local paths in that original proof record historical provenance;
the replay has no dependency on those paths.

The replay passes 4,140 exact rational vertex inequalities, including
540 Bellman checks for all sixty fixed paths, both closed scalar
certificates, all eight physical eigenperiod edges and all eleven
physical matrices with their original preparation fees. Closing (205.1)
gives the product of two triangles with vertices
$(1/2,1/6),(1/2,1/2),(5/6,5/6)$, hence nine product vertices. Each
specified path slack is affine, so vertex nonnegativity proves the full
parameter quantifier. Each eigenperiod update supplies an attaining
predecessor and all its competitor inequalities. No concave minimum is
declared bounded above merely from its vertex samples.

The continuation author supplied the upper-angle cone, five-column
axis-dependent certificate and proof. The Theory writer independently
checked the analytic all-word induction, componentwise duration transfer,
all original controls and endpoints, and replayed the exact source.
A separate writer reconstruction, importing no author code, verified
540 fixed-path slacks, 540 full native pair minima, 72 physical period
updates, 1,080 replacement corner component comparisons and 243
singular-start complete blocks over the nine vertices. The affine
vertex span has rank five. These finite checks support the displayed
proof; the all-word and endpoint conclusions follow from its analytic
induction and bounds.

The original game and open questions belong to Tom Meyerovitch and
Aidan Young. The base volume and §§182–183,199–204 supply the scalar/reset,
finite raw-row column and physical-transfer antecedents. The author
read and reused the prior §204 proof for those conventions and methods;
that prior theorem is not presented as new here. The captured original
arXiv v1 HTML was checked at the whole-walk finite game and Q6.1, without
claiming a live latest-version or exhaustive priority check. The author's
bounded discovery inspection is not an upper-bound proof. This addition
is ordinary mathematics with exact finite replay, without Lean/kernel
acceptance. General exact optimization for unequal-axis quadruples
outside the proved regimes, profitable mixing there, general K membership
in Q6.1 and Question 6.2 remain unresolved.

## 追加锚（本行以下为增补区）

## 206. Sharp all-toll preservation and exact high-toll optimization on the actual unequal-axis game

This append uses the fixed antecedent Theory revision
`63a3e9fc7fc0e0445a585a5aa36f9329e873ff51`, including §§200 and 203–205.
It retains the literal eleven-edge preparation game and its six-edge core.
The restriction $r_i<\theta_i$ is now removed. The all-toll preservation
boundary, whole offline response and exact high-toll reduction below are
additional results; they do not settle arbitrary critical optimization or
small-toll mixing.

Meyerovitch and Young, *Rationality and computability of the covering radius
for sofic shifts*, [arXiv:2603.21449v1, §4](https://arxiv.org/html/2603.21449v1#S4),
define the finite game by Alice's whole walk followed by Bob's whole response.
We use their displayed formula preceding (6), with Bob in $G$ and Alice in
$H$, rather than the adjacent prose's $H/H$ typo. Their
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)
asks for finite-time exact output and membership in $K=\mathbb Q(\sqrt2)$
for arbitrary primitive graphs. Both requests remain open in this append.
Fresh independent downloads of the abstract and v1 HTML on 11 December 2026
Singapore time matched the author's captured bytes; the abstract listed
only v1, submitted 22 March 2026 at 23:37:47 UTC.

### 206.1. Literal parameters, physical time and starts

Take unequal irrational $\theta_X,\theta_Y\in K\cap(0,1)$ and arbitrary
finite $r_X,r_Y\in K$, $r_i>0$. The comparisons below also hold for real
parameters in these ranges. For local indices $(0,\mathrm{active},\mathrm{parked})$
and $d=t$ or $t-1$, set

$$
C(d)=\begin{pmatrix}0&\min(1,1-d)&1\\
-\max(0,-d)&0&1\\0&-r&0\end{pmatrix},\qquad
M_X(d)_{ij}=C(d)_{ij}+(-d,2d,-d)_j/3.
\tag{206.1}
$$

For $X$ use $t=\theta_X,r=r_X$; for $Y$ use its own parameters and exchange
indices $1,2$ in both rows and columns. Retain

$$
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
$$

Alice's four critical edges $X_\pm,Y_\pm$ go $A\to B$, her compulsory
return $R$ goes $B\to A$, and $L$ goes $A\to A$. Bob has all nine directed
edges on $0,1,2$. The eleven-edge game adds the four preparations obtained
by replacing $-r$ in (206.1) by $1$ and subtracting $10$ from every entry,
and $U_I=R-10:A\to B$. Every edge has duration one. Alice's two adjacency
matrices are $\begin{pmatrix}1&4\\1&0\end{pmatrix}$ and
$\begin{pmatrix}1&9\\1&0\end{pmatrix}$; their squares are positive, as is
Bob's adjacency. These are actual primitive graph instances with all original
labels, rather than an added dominated component.

For an incoming conditional Bob row $S$ define

$$
F_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad W(w;S)=\min_j F_w(S)_j.
\tag{206.2}
$$

Initialize $S=0$ for free Bob start, or $S_h=0,S_i=+\infty$ for $i\ne h$
for prescribed start $h$. Alice's start may independently be prescribed or
free. Both terminal vertices are free throughout. Splitting a whole Bob
walk at its last physical edge proves (206.2); no intermediate minimum
restarts Bob. The maps preserve order, commute with scalar shifts and are
nonexpansive in the sup norm on finite rows. Every return gives

$$
F_R(T)=s\mathbf1+(0,x,y),\qquad s=\min T,\quad 0\le x,y\le1.
\tag{206.3}
$$

This follows directly from its three column minima, also for a nonempty
singular input. In particular $R$ preserves the terminal minimum, and
$L$ sends every row to $(\min S-1)\mathbf1$.

**Lemma 206.1 (Same-horizon elimination of every charged preparation).**
The optimized eleven-edge and six-edge scores agree at every finite
physical horizon, for every independently prescribed/free pair of starts,
with both terminals free. More generally the same replacement proof works
at a common preparation fee

$$
T\ge T_*:=3+\max(1-\theta_X,1-\theta_Y)/3.
\tag{206.4}
$$

This is the exact necessary and sufficient fee for simultaneous entrywise
replacement of all preparation-return pairs by $LL$, not a claim about
necessity for other global preservation arguments.

**Proof.** The maximum entries of an uncharged preparation followed by its
physical $R$ are $1-t/3$ for plus, $1+(1-t)/3$ for minus, and $1$ for
$U_I$. Literal min-plus multiplication gives these maxima and $R\otimes R=R$.
The minus pair's $(0,\mathrm{parked})$ entry is $1+(1-t)/3$. Since
$L\otimes L$ is the constant matrix $-2$, (206.4) is necessary and sufficient
for all these entrywise comparisons. The maximum uncharged single-edge
entries are respectively $1+2t/3$, $1+(1-t)/3$ and $1$. Their sufficient
fees for replacement by $L$ are at most $8/3<T_*$. Thus a last unmatched
preparation can also be replaced. Complete pair replacements retain duration
two and endpoints $A,A$; the final single replacement retains duration one
and changes only the free Alice terminal. Entrywise order propagates through
every prefix/suffix, including singular starts. Each original word is
dominated by a core word of exactly the same horizon and initial vertices.
The reverse word-set inclusion proves equality. The fee remains $10$ below.
$\square$

**Lemma 206.2 (Exact all-toll loop reduction).** Let $A_k$ be the optimized
score from zero over $k$ critical-return pairs, with $A_0=0$. There exists
a finite real $v_c$ such that

$$
2kv_c-1\le A_k\le2kv_c.
\tag{206.5}
$$

For words starting and ending at Alice $A$ with free Bob start, the exact
horizon-$n$ optimum is

$$
B_n=\max_{0\le k\le\lfloor n/2\rfloor}\{A_k-(n-2k)\}.
\tag{206.6}
$$

For the original free-terminal game, from every independently
prescribed/free pair of starts,

$$
V=\max(v_c,-1),\qquad V_n=nV+O(1).
\tag{206.7}
$$

**Proof.** A pair word ending at minimum $s$ has its entire row between
$s\mathbf1$ and $(s+1)\mathbf1$, by (206.3). Concatenation and monotonicity
give $A_k+A_l\le A_{k+l}\le A_k+A_l+1$. Fekete's lemma for $A_k$ and
$A_k+1$ gives the same normalized limit $2v_c$ and (206.5).

Split any $A$-to-$A$ word into critical blocks separated by $b$ copies of
$L$. The actual reset identity of $L$ gives exactly the sum of the block
scores from zero, minus $b$. Superadditivity bounds this by $A_N-b$, where
$N$ is the total pair count. One optimizing $N$-pair block followed by all
$b$ loops attains this bound. This proves (206.6), without a restart or
wordwise rearrangement assertion for arbitrary words. Equation (206.5)
then gives $B_n=n\max(v_c,-1)+O(1)$: use $k=0$ if $v_c\le-1$, and
$k=\lfloor n/2\rfloor$ otherwise, retaining the possible one-edge loop.

For prescribed starts, process $R$ first from Alice $B$, or the first
complete $A$-to-$A$ block of length at most two from $A$. The resulting
finite row has form (206.3), with uniformly bounded initial scalar at the
fixed parameters. Remove a possible final unmatched critical edge as well.
Every matrix entry is bounded at the fixed input, so these deletions cost
$O(1)$; the square-row discrepancy from its constant minimum is at most one
for every subsequent suffix. This proves the upper bound for all original
words. For the lower bound, $L$ from $A$, or $RL$ from $B$, produces the
actual constant row $-\mathbf1$ from every Bob start. Append an optimizing
critical word with at most one padding loop, or only loops. These are lawful
words at every sufficiently large horizon and yield the matching lower
bound. Small horizons are absorbed in the constant. Free Alice start takes
the maximum of its two prescribed-start optima. Lemma 206.1 transfers the
result to the eleven-edge game at the same horizons. $\square$

**Lemma 206.3 (A single whole offline response with sign and switch costs).**
Write $\rho_i=1-r_i+2\theta_i/3$, $p(X)=2,p(Y)=1$. For a $k$-pair critical
word $w$, let $k_i$ count axes, $N_-$ minus signs and $S_w$ successive changes
of axis. For every finite incoming row $S$,

$$
W(w;S)\le S_{p(i_1)}+\sum_i k_i\rho_i-\frac23N_--S_w-1.
\tag{206.8}
$$

If both $r_i\ge1+\theta_i$, equality holds in (206.8) for every square
input $s\mathbf1+(0,x,y)$, $0\le x,y\le1$.

**Proof.** Start Bob at the first axis's parked vertex. For each critical
edge take parked-to-active, of cost $-r_i+2d/3$. On the next $R$, go to the
parked vertex of the next requested axis. This costs one for equal axes and
zero for different axes. On the last $R$, take any zero-cost outgoing edge;
its terminal is free. This is one matched whole responding walk, of cost

$$
S_{p(i_1)}+\sum_j(-r_{i_j}+2d_j/3)+k-1-S_w,
$$

which is exactly (206.8). Dependence on the next axis is permitted by the
original offline order.

For equality, write $r=1+t+z$, $z\ge0$. Direct column minima of the TWO
physical updates on any square input give

$$
F_{i_\pm R}(S)=C_i+
\left[S_{p(i)}+\rho_i-1-\frac23\mathbf1_{\pm=-}\right]\mathbf1,
\qquad C_X=(0,0,1),\ C_Y=(0,1,0).
\tag{206.9}
$$

Here the coupling edge followed by $R$ attains all three native output
minima. For plus, after removing the common shift the active minimum uses
$\min(x+t,1,y+t-r)=y-1-z\le0$, and the new parked coordinate is
$\min(1,r-t)=1$. For minus, $\min(x,y-r)=y-r<1-t$ and the new parked
coordinate is $\min(1,1-t+r)=1$. These inequalities include every competing
physical path and all seam ties. After the first pair the phase is $C_i$;
its parked coordinate for the next axis is one for equal axes, zero for
unequal axes. Iterating (206.9) therefore makes (206.8) an equality for the
whole word. $\square$

**Theorem 206.4 (Exactly solved unbounded-toll region and physical finite horizons).**
If $r_i\ge1+\theta_i$ on both axes and $\rho=\max_i\rho_i$, then

$$
A_k=k\rho-1\quad(k\ge1),\qquad
v_c=\rho/2,\qquad V=\max(-1,\rho/2)\in K.
\tag{206.10}
$$

A five-state weighted graph computes every free-terminal finite-horizon
score from free Bob start exactly. Finitely many exact initial transients
extend it to every prescribed start. For free Bob start and Alice $A$, put
$H_0=0$; for $n\ge1$ its exact original optimum is

$$
H_n=-n+\max\left(0,\lfloor n/2\rfloor(\rho+2)-1,
                       \lceil n/2\rceil(\rho+2)-2\right).
\tag{206.11}
$$

For Alice $B$ the horizon-$n$ optimum is $H_{n-1}$, $n\ge1$.

**Proof.** Lemma 206.3 bounds every critical word by $k\rho-1$. For a
maximizing axis write $r=1+t+z$. Its plus edge and return satisfy, in local
indices,

$$
(0,0,1)\xrightarrow{M_+}(-t/3,-t/3-z,1-t/3)
\xrightarrow{R}(0,0,1)+\rho\mathbf1.
\tag{206.12}
$$

From zero the first pair gives $(0,0,1)+(\rho-1)\mathbf1$. Thus the
all-plus word attains $k\rho-1$ for every $k$; (206.7) proves (206.10).
This is a matching lower proof for the entire unbounded regime, rather
than an upper certificate or a sampled cycle.

For exact duration-one states use $A_0,A_X,A_Y,B_X,B_Y$, initialized at
$A_0$. From each $A_h$, $L$ has weight $-1$ to $A_0$. Axis-$i$ plus/minus
edges lead to $B_i$ with weights $\rho_i-1+\mathbf1_{h=i}$ and that
quantity minus $2/3$, taking the indicator to be zero at $h=0$.
$R:B_i\to A_i$ has weight zero. All five states are allowed terminals.
Equation (206.9) proves the pair transitions. An unmatched last critical
edge has the same terminal score as its completed pair, because $R$
preserves the minimum of every row. Although its raw intermediate row
may depend on $h$ and the sign, its only continuation is $R$, whose output
phase is $C_i$ and whose minimum gain is zero. This proves the exact
weighted quotient, including odd horizons. For a prescribed Bob start,
keep the first critical edge and its return literally: this gives a known
square row, and the next critical pair obeys (206.9). Any $L$ immediately
enters $A_0$. These give finitely many initial states and exact field
weights. An initial $R$ handles Alice start $B$.

For (206.11), a word containing $k\ge1$ critical edges and $b$ loops has
score at most $k\rho-b-1$, using the exact reset at each loop and the fact
that a final unmatched edge has the completed pair's minimum. All loops
before one all-plus block on the best axis attain equality. An $A$-ending
word has $n=2k+b$; a $B$-ending word has $n=2k+b-1$. Maximize the two
linear expressions at their largest feasible $k$ when $\rho+2\ge0$;
when $\rho+2<0$, all critical candidates lose to $L^n$. This is precisely
(206.11). The initial $R$ from $B$ gives the zero row at cost zero for free
Bob start. Lemma 206.1 preserves these optima in the eleven-edge game.
The rate-attaining infinite physical words are $L^\infty$ if
$\rho/2\le-1$, and $L(i_+R)^\infty$ from $A$ or $RL(i_+R)^\infty$ from
$B$ if $\rho/2\ge-1$. Nonexpansiveness and the actual reset transfer the
lower bound to every Bob start; partial periods have bounded cost. $\square$

**Theorem 206.5 (Sharp closed preservation boundary).** For all the positive
tolls in §206.1, put $D=\min_i(r_i-2\theta_i/3)$. Then

$$
V=v_c\ \Longleftrightarrow\ D\le3,\qquad
V=-1\ \Longleftrightarrow\ D\ge3.
\tag{206.13}
$$

If $D\ge3$, $v_c=(1-D)/2$; thus at $D=3$ both values are exactly $-1$,
whereas at $D>3$ the retained loop strictly improves the critical value.
For every supplied $z\in K$ the exact closed reduction is

$$
V\ge z\quad\Longleftrightarrow\quad[z\le-1\ \text{or}\ v_c\ge z].
\tag{206.14}
$$

Inside Theorem 206.4's domain this is a terminating field comparison,
including equality. Outside it, (206.14) is a reduction to the remaining
critical optimization, not a universal algorithm.

**Proof.** At arbitrary positive $r$, a single axis's all-plus period has
rate

$$
v_i^+=-t/6+\tfrac12\min(0,1+t-r).
\tag{206.15}
$$

The high-toll branch is (206.12). For $r\le1+t$ put $\kappa=t-r\ge-1$
and $C=(\min(0,\kappa),\kappa,0)$. Literal column minima give
$F_{M_+}(C)=C-t\mathbf1/3$ and $F_R(C)=C$: check separately
$\kappa\ge0$ and $-1\le\kappa\le0$. Nonexpansiveness transfers this
finite eigenrow to zero and, after one physical edge, every prescribed
Bob start. If $D<3$, an axis realizing $D$ has either
$v_i^+=-t/6>-1$ or $v_i^+=(1-r+2t/3)/2>-1$. Hence $v_c>-1$ and (206.7)
gives $V=v_c$. If $D\ge3$, each $r_i\ge3+2\theta_i/3>1+\theta_i$,
so Theorem 206.4 gives $v_c=(1-D)/2$. This proves all equality and strict
cases in (206.13). Equation (206.14) follows directly from (206.7).
$\square$

### 206.2. The actual cocycle, fixtures, attribution and remaining problem

For completeness, the unrestricted-toll square-row update has a new plus
floor. In local active/parked coordinates write
$z=\min(x+t,1,y+t-r)$, $\alpha=(-z)_+$,
$u=\min(x,y-r)$ and $\beta=(1-t-u)_+$. The native output is
$(s+g)\mathbf1+(0,x',y')$, with

$$
\begin{array}{c|c|c|c}
 &g&x'&y'\\\hline
+&-t/3-\alpha&\max(z,0)&\min(1,y+\alpha)\\
-&(1-t)/3-\beta&\max(u-(1-t),0)&\min(1,y+\beta).
\end{array}
\tag{206.16}
$$

First taking the three critical column minima and then the three return
minima proves this formula. Extending §203's old plus gain $-t/3$ to
$z<0$ would be incorrect. The preparation alphabet itself is unchanged:
from $L$, balanced $X$ and $Y$ preparation pairs, padded by $U_I R$, still
reach at physical time $1+4k$ the $(k+1)^2$ phases

$$
(-1-20k)\mathbf1+c(\{a\theta_X\},\{b\theta_Y\}),\quad
0\le a,b\le k,\qquad
c(x,y)=(-(x+y),2x-y,2y-x)/3.
$$

Their projective closure is the full square by irrationality of each angle,
as in §203. The exact high-toll weighted quotient computes whole-word
minimum scores after dominated preparations are eliminated; it does not
identify the eleven-edge physical reachable rows with one register.

For exact fixtures set $a=\sqrt2/2$, $b=1/2+\sqrt2/5$. With
$r_X=1+a+1/5$, $r_Y=1+b+2/5$ one gets
$v_c=V=-\sqrt2/12-1/10$. With $r_X=3+2a/3$,
$r_Y=3+2b/3+1/10$ both values equal $-1$. With
$r_X=3+2a/3+1/10$, $r_Y=3+2b/3+1/5$ one gets
$v_c=-21/20$ while $V=-1$.

The [exact author proof](../../../replay/q61-206/proof.txt),
[standalone exact replay](../../../replay/q61-206/replay.py) and
[provenance](../../../replay/q61-206/provenance.json) retain the author's
sealed bytes. Run `python3 -B replay.py` and `python3 -B independent_check.py`
with assertions enabled and Python 3; only the standard library is needed.
The author output reproduced byte for byte after the author's live CLI
exited. Its affine certificates cover the whole unbounded high-toll domain;
the independent replay expands the physical matrices separately and checks
all starts, compulsory returns, actual whole responses and finite horizons.
Bounded enumeration supplements the universal proofs above.

The base volume and continuations own the full-row min-plus comparison,
scalar reset and transport framework. Sections 200 and 203 supply the
return-square lemma, almost-additivity and reachable preparation grid;
§§203–205 supply the earlier raw-column and pure-axis cones. The new
results are the exact all-toll preparation elimination, loop reduction,
sharp boundary, whole-walk sign/switch certificate and matching unbounded
high-toll optimization, including its physical finite-state quotient.
No exhaustive external novelty claim is made. Profitable mixing or universal
no-mixing in $0<r_i<\theta_i$, arbitrary remaining critical quadruples,
general Question 6.1 and Question 6.2 remain open here. This is ordinary
mathematics and executable exact arithmetic; no Lean/kernel or frozen
acceptance is asserted.

## 追加锚（本行以下为增补区）
## 207. Finite above-angle quotients and the closed two-axis no-mixing value

This append follows §206 at fixed Theory revision
`09c8d757e653656ade1402a163469f97f895b2de`
([Theory PR #1182](https://github.com/the-omega-institute/trureturing-source-theories/pull/1182)).
It uses the literal matrices (206.1), $R$, $L$ and duration-one edges of
§206.1. Each orientation initially has one parameter pair
$0<t_i=\theta_i<1$, $r_i\ge t_i$, and $a_i=r_i-t_i\ge0$.
There is no upper bound on either toll. The proofs hold for real inputs;
exact algorithms assume inputs in $K=\mathbb Q(\sqrt2)$ with its positive
real embedding. Equal or rational angles are allowed as well as unequal
irrational angles. Both terminals remain free; either player's start can
independently be prescribed or free.

The source question is Meyerovitch and Young, *Rationality and computability
of the covering radius for sofic shifts*,
[arXiv:2603.21449v1, §4, displayed game before (6)](https://arxiv.org/html/2603.21449v1#S4.E6)
and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1).
Alice selects one whole walk, then Bob selects one whole responding walk.
As in §206, the displayed formula fixes Bob in $G$ and Alice in $H$.
The results here answer both parts of Q6.1 for this above-angle family,
including its finite-alphabet extension below, rather than arbitrary
primitive graph pairs.

**Lemma 207.1 (Literal above-angle pair maps, with every tie).**
For a post-return row $s\mathbf1+(0,x,y)$ in local
$(0,\mathrm{active},\mathrm{parked})$ indices, $0\le x,y\le1$, a critical
edge followed by its compulsory return has normalized phase and scalar
increment

$$
\begin{array}{c|c|c|c}
 &g&x'&y'\\\hline
+&-t/3-\max(0,a-y)&\max(0,\min(x+t,y-a))&\max(y,\min(1,a))\\
-&(1-t)/3+\min(x-(1-t),y-1-a)&0&1.
\end{array}
\tag{207.1}
$$
Every minus resets to its orientation's seed $C_i$, locally $(0,0,1)$.
Every plus with $a\ge1$ also resets to that seed. The scalar increment
already equals the minimum after the first physical edge; the return has
minimum increment zero.

**Proof.** Remove the common column shift $-t/3$ for plus. Directly from
(206.1), the three output column minima are
$(0,\min(1,x+t,y-a),y)$. Put $z=\min(1,x+t,y-a)$ and
$\alpha=\max(0,-z)=\max(0,a-y)$. Applying $R$ and normalizing gives
$(0,\max(0,z),\min(1,y+\alpha))$. Since $y\le1$, these are exactly the
plus entries of (207.1). In particular if $a\ge1$ then $z\le0$ and the
output is $(0,0,1)$.

For minus put $q=1-t$ and remove the common shift $q/3$. The raw row is
$(\min(0,x-q),m,y)$, where $m=\min(x-q,y-1-a)$:
the other active-column term $t$ cannot improve $y-1-a\le0$.
Here $m\le0$, $m\le\min(0,x-q)$, and $y-m\ge1$.
Thus $R$ sends this row to $(m,m,m+1)$, giving the minus entries.
The zero-cost outgoing edge from every Bob vertex and nonnegative entries
of $R$ show that $R$ preserves every incoming minimum. All comparisons
above are weak, so no branch tie has been discarded. $\square$

**Theorem 207.2 (Finite physical quotient at every above-angle toll).**
For the two-axis game, the optimized original eleven-edge score at every
finite physical horizon is computed by a finite weighted graph, with exact
initial states for all prescribed/free starts and every state an allowed
terminal. At field inputs the graph is constructible in finite time, its
maximum reachable cycle mean is the original limiting value in $K$, and
comparison of that value with any supplied closed threshold in $K$
terminates, including equality.

**Proof.** Work first at Alice $A$ immediately after a return. Include zero
and the finitely many square phases obtained by literally processing the
first critical-return pair from each singular Bob start at $A$, and the
first $R$ from each Bob start at $B$. By (206.3) all these phases lie in
$[0,1]^2$. Minus and high-plus actions reset to one of the two seeds, so
only consecutive low-plus actions ($a_i<1$) require a finiteness proof.

For one low axis the first plus sets $y$ to $\max(y,a_i)$ and ensures
$0\le x\le y-a_i$. Thereafter $y$ is fixed and
$x\mapsto\min(x+t_i,y-a_i)$ reaches its cap in at most
$\lceil1/t_i\rceil$ further steps. Thus there are finitely many phases
before the first switch, including runs of arbitrary length.
At a switch from $i$ to $j$, the local coordinates exchange. Since the old
$x\le y$, the term $x-a_j$ beats $y+t_j$ in the new active cap. Writing
$z=\max(x,a_j)$, the switched phase has new active $z-a_j$ and parked $z$.
It is fixed under further $j$-plus actions. After this first switch every
phase is saturated in this sense, and two switches from $i$ back to $i$
update the parked value by

$$
y\longmapsto\max(y-a_i-a_j,a_i).
\tag{207.2}
$$
If $a_i+a_j>0$, repeated switch pairs reach $a_i$ after finitely many
steps. If $a_i+a_j=0$, the map is the identity. Each of the finitely many
pre-switch phases therefore has a finite continuation set. If fewer than
two axes are low, no alternation of low axes occurs. This proves finite
forward reachability from the finite seed set, including all seams.

For each reachable square phase put a node at Alice $A$. Keep each critical
edge as ONE edge to its actual normalized intermediate row at Alice $B$;
keep the subsequent $R$ as ONE edge back to $A$. The edge weights are
increments of the row minimum. Retain $L$ with weight $-1$ to the zero
phase. Add the singular initial states and their literal first actions;
a start at $B$ has its literal initial $R$. A free Bob start is the zero
row, while a prescribed start $h$ is the row zero at $h$ and $+\infty$
elsewhere. A free Alice start takes the maximum over $A,B$ roots.

Splitting Bob's complete walk at its last edge proves the conditional-row
recursion (206.2). Normalization commutes with scalar shifts, so induction
on physical time identifies each graph path weight with the minimum over
all compatible whole Bob walks for that fixed Alice word. Maximizing graph
path weights therefore gives the core optimum at exactly the same horizon.
Every node is a terminal: an unmatched critical edge pays its literal
one-edge minimum, unchanged by a hypothetical return. No realized Bob walk
is observed when selecting the Alice word.

Lemma 206.1 gives exact same-horizon equality with the eleven-edge game:
a charged preparation and $R$ are entrywise dominated by $LL$, and a last
unmatched preparation by $L$. The fee is $10$, exceeding
$3+\max_i(1-t_i)/3$; duration and initial vertices are preserved and the
changed final Alice vertex is free. Singular Bob starts respect entrywise
order. Thus the quotient computes optimized scores, without claiming that
all preparation-reachable physical rows themselves are finite.

For a finite weighted graph, deleting cycles bounds every length-$n$ path
by $n\lambda+O(1)$, where $\lambda$ is the maximum mean of its reachable
cycles. A path to an attaining cycle followed by repetitions and a partial
last repetition gives $n\lambda-O(1)$ at EVERY sufficiently large $n$,
since every node is a legal free terminal. Thus no congruence of physical
horizons is omitted. Lemma 206.2, or its explicit $L$ and $RL$ resets and
bounded square-row discrepancy, gives the same limiting value from each
of the prescribed roots. An attaining graph cycle is a legal repeated
Alice word. Its partial periods and the finite initial word have bounded
cost; no feedback strategy is used.

At field inputs every normalized coordinate and weight stays in $K$.
Exact forward reachability terminates by the proof above. Maximum cycle
mean algorithms, or enumeration of finitely many simple cycles, use only
field operations, comparisons and division by positive integers. Hence the
mean belongs to $K$ and every closed threshold comparison is decidable.
$\square$

**Theorem 207.3 (Closed no-mixing value for one angle per orientation).**
For each high axis ($a_i\ge1$) set $w_i=1-a_i-t_i/3$. For each low axis
($0\le a_i<1$) put

$$
\begin{aligned}
s_i(k)&=\min(kt_i,1-a_i),\qquad N_i=\left\lceil(1-a_i)/t_i\right\rceil,\\
h_i(k)&=\tfrac13-\max(1-t_i-s_i(k),a_i),\\
w_i&=-t_i/3+\max\left(0,\max_{0\le k\le N_i}\frac{h_i(k)}{k+1}\right).
\end{aligned}
\tag{207.3}
$$
Then the actual eleven-edge free-terminal value from every prescribed/free
pair of starts is

$$
V=\tfrac12\max(-2,w_X,w_Y),\qquad V_n=nV+O(1).
\tag{207.4}
$$
Mixing the two orientations cannot strictly improve the best single-axis
value with the physical loop retained. All maxima and the ceiling can be
computed by finite exact comparisons at field inputs, retaining ties.

**Proof.** At a high seed a plus has gain $w_i$ and a minus $w_i-2/3$.
At any square phase the high-plus gain is $w_i+y-1\le w_i$, and the
high-minus gain is exactly $2/3$ less. For a low seed $C_i$, $k$ plus
actions give $(x,y)=(s_i(k),1)$ with gain $-kt_i/3$; the following minus
has gain $-t_i/3+h_i(k)$ and returns to $C_i$. Pure plus has limiting
gain $-t_i/3$ per pair. Once $k=N_i$, the numerator $h_i(k)$ is constant;
positive ratios can only decrease afterwards, and nonpositive ratios are
dominated by zero. These observations give all lower candidates in (207.3),
realized by actual repeated single-axis words. Every square phase reaches
$C_i$ after one minus; the initial $L$ or $RL$ handles every prescribed
start. The loop has physical rate $-1$.

For the upper bound put $w=\max(-2,w_X,w_Y)$. Let
$c_i=w+t_i/3\ge0$ for a low axis and $c_i=0$ for a high axis.
Center every pair gain by $w$. Mark every minus and high plus as a reset.
We prove that any segment from the seed $C_i$ immediately after one reset
through the next reset ending at $C_j$ has centered score at most $c_i-c_j$.
Between resets there are only low plus actions; their centered gains are
at most $-c_\ell\le0$ by (207.1).

If the final reset is high, its centered gain is at most zero. The segment
bound follows, whether the initial seed is low or high. If the initial
seed is high and final reset low, there is only one available low
orientation. Its first plus reads parked input zero and produces
$(x,y)=(0,a_j)$, fixed under further plus actions. A direct low minus also
reads parked zero. The final minus therefore has centered gain at most
$-c_j-2/3$, proving this endpoint case.

Now take two low endpoint axes. Starting at $C_i$, let $k$ count initial
plus actions on $i$ before any orientation change and write $x=s_i(k)$.
Their centered gain is $-kc_i$. The comparison block with the same
$k$ plus actions followed immediately by $i$-minus has centered gain

$$
-(k+1)c_i+h_i(k)\le0,\qquad h_i(k)\ge x-2/3\ge-2/3.
\tag{207.5}
$$
The first inequality is the single-axis maximum; the second follows from
$a_i\le1-x$ and $1-t_i-x\le1-x$.
For an arbitrary low-minus input its excess over $-t_j/3$ obeys

$$
g_j^-(u,y)+t_j/3\le y-2/3-a_j.
\tag{207.6}
$$
This is immediate from the second entry in the minus minimum of (207.1).

If a plus switch occurs, its new parked value is $\max(x,a_j)$ and its
active value is that parked value minus $a_j$. Before reaching a floor,
all later switched parked values are at most $x$. Once a floor is reached,
the active value is zero and every later switch reaches its new floor.
Same-axis plus actions leave these saturated phases fixed. At the final
minus, therefore, either its parked input is at most $x$, or it equals its
own floor, or it is zero when the final minus uses the opposite orientation
to the last floor phase. Equations (207.5)–(207.6) bound its excess by
$h_i(k)$ in every case. If the only switch is the final minus itself, its
parked input is $x$, giving the same bound. If there is no switch, the
comparison block in (207.5) applies directly. All other plus actions have
nonpositive centered gains. Hence the segment score is at most

$$
-kc_i-c_j+h_i(k)\le c_i-c_j.
\tag{207.7}
$$

Sum over reset segments; their endpoint potentials telescope. A prefix
before the first reset has only low plus actions and one bounded reset,
and a tail after the last reset has only low plus actions. Thus every
critical word of $m$ pairs has gain at most $mw+O(1)$, uniformly over its
length. If there are no resets, all its centered gains are nonpositive.
The finitely many initial phases add a bounded constant. Lemma 206.2
then bounds the original loop-retaining value by $w/2$. The lower words
already constructed attain it, with bounded initial and partial-period
cost at every sufficiently large physical horizon. Theorem 207.2 supplies
the exact finite-horizon quotient. This proves (207.4). $\square$

**Theorem 207.4 (Full finite-alphabet quotient for two orientations).**
Allow each of the two orientations any nonempty finite set of parameter
labels $(t_\ell,r_\ell)$ with $0<t_\ell<1$ and $r_\ell\ge t_\ell$,
retaining both signs for every label. Give every critical and preparation
edge the same $A\to B$ endpoints, the same compulsory $R$, and the same
$L$. Then all conclusions of Theorem 207.2 hold for this entire finite
alphabet. This theorem asserts a finite quotient, not formula (207.4)
for multiple angles in one orientation.

**Proof.** Put $a_\ell=r_\ell-t_\ell$. Minus and high plus still reset to
the orientation's seed. After the first low plus, express a square phase
in its most recent orientation by parked value $y$ and difference
$b=y-x\ge0$. For a new low plus in the same orientation, (207.1) gives

$$
(y',b')=\begin{cases}(y,\max(b-t_\ell,a_\ell)),&y\ge a_\ell,\\
(a_\ell,a_\ell),&y<a_\ell.
\end{cases}
\tag{207.8}
$$
For a new low plus in the other orientation the active cap wins, so

$$
y'=\max(y-b,a_\ell),\qquad b'=a_\ell.
\tag{207.9}
$$
Every change of $b$ is a reset to one of finitely many $a_\ell$ or a
subtraction of a positive $t_\ell$, remaining nonnegative. Starting from
$b\le1$, between resets there are at most
$\lfloor1/\min_\ell t_\ell\rfloor$ such subtractions. Include also the
finitely many values obtained by the first low plus from each initial
square seed. Thus the possible $b$ form a finite set $B\subset[0,1]$.

Each change of $y$ leaves it unchanged, resets it to one of the finitely
many $a_\ell$, or subtracts a member of $B\setminus\{0\}$.
If this last set is nonempty its minimum $\delta$ is positive, so at most
$\lfloor1/\delta\rfloor$ positive subtractions occur between resets of
$y$. There are only finitely many ordered subtraction words of that bounded
length from finite seeds. If the last set is empty only unchanged values
and resets occur. Thus $y$, and hence $(x,y)$, range over finite sets.
This also covers zero differences, irrational parameters and all ties.
If there are no low labels, the reset argument alone suffices.

Use the exact same physical-edge realization and finite initial states
as in Theorem 207.2. Lemma 206.1's entrywise calculation applies label by
label at common fee $T\ge3+\max_\ell(1-t_\ell)/3$, in particular $T=10$.
With $m$ parameter labels, Alice's core and full adjacency matrices are
$\left(\begin{smallmatrix}1&2m\\1&0\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}1&4m+1\\1&0\end{smallmatrix}\right)$;
their squares are positive. Bob retains all nine directed edges. Thus
these are actual finite primitive graph pairs. Exact finite-horizon
optimization, all-start asymptotics, $K$-membership and closed-threshold
decidability follow from the already proved finite graph argument.
$\square$

### 207.1. Executable verification, provenance and scope

The [supplied pair proof](../../../replay/q61-207/proof.txt),
[no-mixing proof](../../../replay/q61-207/no-mixing.txt),
[finite-alphabet proof](../../../replay/q61-207/finite-alphabet-extension.txt),
[supplied exact replay](../../../replay/q61-207/replay.py) and
[independent physical-edge replay](../../../replay/q61-207/independent_replay.py)
are retained with [provenance](../../../replay/q61-207/provenance.json).
Run both Python scripts with `python3 -B` and assertions enabled from that
bundle; only the standard library is required. The supplied replay checks
literal rows, seams, all eight independently prescribed/free start roots,
whole Bob paths, physical horizons and exact cycle certificates. The new
replay shares only its exact scalar type and independently expands the
matrices, constructs reachable physical states, compares literal horizons,
and certifies the formula on 32 exact fixtures by feasible potentials and
attaining tight cycles. It also checks multiple-label literal transitions
and horizons, including zero-excess seams. Finite fixtures supplement the
universal proofs; they do not establish them.

The supplied Oracle receipt identifies a Pro review of the pair-level
no-mixing argument. That review lacked the complete §206 dependencies and
confused PR #1182 with a PR in a different repository. Here the fixed
Theory SHA, original §206 text and actual physical-edge transfer were
checked directly. No theorem relies on the Oracle's external locator or
its conditional verdict. The root's earlier 32 independent literal
cycle-mean comparisons are additional evidence; the newly executed
32-fixture certificates above are separately reproducible.

The manuscript's existing min-plus framework, §206.1's exact preparation
elimination and §206.2's loop/start transfer are antecedents. The supplied
research drafts originate the above-angle finite quotient, two-axis
reset-segment no-mixing proof and finite-alphabet extension; this append
provides their full integrated proof and independent replay. These are
repository-derived results, with no exhaustive external novelty claim.
No Lean/kernel or frozen acceptance is asserted. The region containing
an axis with $r_i<t_i$, arbitrary primitive graph pairs, and general Q6.1
and Q6.2 remain open here. The separate mixed-reset-axis and
mixed-seam-rotation drafts are outside this append.

## 追加锚（本行以下为增补区）
