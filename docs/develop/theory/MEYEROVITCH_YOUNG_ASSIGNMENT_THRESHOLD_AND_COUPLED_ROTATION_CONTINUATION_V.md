# Meyerovitch–Young assignment thresholds and coupled rotations, continuation V

This volume continues [continuation IV](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_IV.md), preserving its physical graphs, conditional-row convention and original offline game. Published text is retained; subsequent additions start after the append anchor.

## 208. Finite mixed optimized-horizon cores and physical irrational-rotation obstructions

This section follows delivered §207, [Theory PR #1184](https://github.com/the-omega-institute/trureturing-source-theories/pull/1184), at fixed Theory revision `54ff6d630793348fef98301f08ee10ec8e7593bb`. It gives a finite optimized-horizon algorithm on a mixed quadrant, and dense actual core rows on the mixed seam and a strict positive strip. The latter obstruct deterministic preservation of every word score; they do not obstruct computation of an optimized value.

Meyerovitch and Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4, displayed game before (6)](https://arxiv.org/html/2603.21449v1#S4.E6), define Alice's whole walk followed by Bob's whole responding walk. We follow the displayed formula with Bob in $G$, Alice in $H$, and free terminals. Their [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) concerns exact value computation and membership in $K=\mathbb Q(\sqrt2)$ for arbitrary primitive graph pairs. The mixed results below do not resolve that unrestricted question or Question 6.2.

### 208.1. Physical definition and the finite mixed class

Keep all eleven duration-one edges of §206.1. Four critical edges $X_+,X_-,Y_+,Y_-$ go $A\to B$; $R$ is the compulsory $B\to A$ return; $L:A\to A$ has every cost $-1$. Bob has all nine directed edges on $0,1,2$. In local indices $(0,\mathrm{active},\mathrm{parked})$, for angle $t$, toll $r$ and $h=t$ or $t-1$, the critical matrix is

$$
C_r(h)=\begin{pmatrix}0&\min(1,1-h)&1\\-\max(0,-h)&0&1\\0&-r&0\end{pmatrix},\qquad
M(h)_{ij}=C_r(h)_{ij}+(-h,2h,-h)_j/3.
\tag{208.1}
$$

Use $t=\theta_X,r=r_X$ for $X$. For $Y$ use its own parameters and exchange indices $1,2$ in BOTH rows and columns, including the column shift. The other matrices are

$$
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
$$

Each of four preparations replaces $-r$ in (208.1) by $1$ and subtracts $10$ from every entry. The fifth is $U_I=R-10:A\to B$. Alice's core and original adjacency matrices are respectively $\begin{pmatrix}1&4\\1&0\end{pmatrix}$ and $\begin{pmatrix}1&9\\1&0\end{pmatrix}$. Their squares and Bob's adjacency are positive, so these remain actual primitive graph instances.

For each physical Alice word use

$$
T_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad F(w;S)=\min_jT_w(S)_j.
\tag{208.2}
$$

A free Bob start is $S=(0,0,0)$; a prescribed start $h$ has $S_h=0$ and other entries $+\infty$. A whole Bob path split at its last edge proves (208.2). No Bob endpoint is observed or restarted. Alice's start may independently be free or prescribed. A finite prefix determines its conditional row before Bob chooses any response.

The return preserves the minimum and sends every nonempty finite or singular row to $s\mathbf1+(0,x,y)$, $0\le x,y\le1$. Indeed its columns give

$$
T_R(S)=(s,\min(S_0+1,S_1,S_2+1),\min(S_0+1,S_1+1,S_2)),\quad s=\min S.
$$

The loop sends it to $(\min S-1)\mathbf1$. For a local square row, put $q=1-t$, $z=\min(x+t,1,y+t-r)$, $\alpha=(-z)_+$, $u=\min(x,y-r)$ and $\beta=(q-u)_+$. Native critical-return updates, retaining all ties, are

$$
\begin{array}{c|c|c|c}
&g&x'&y'\\\hline
+&-t/3-\alpha&\max(z,0)&\min(1,y+\alpha)\\
-&q/3-\beta&\max(u-q,0)&\min(1,y+\beta).
\end{array}
\tag{208.3}
$$

These are the three column minima of (208.1), followed by $R$, as in (206.16). The scalar gain $g$ is already the actual one-edge minimum, since $R$ preserves minima. Extending the below-angle plus gain to $z<0$ without $-\alpha$ would be incorrect.

**Lemma 208.1 (Finite single below-angle orbit from every fixed square seed).** If $0<r<t<1$ and $t$ is irrational, all critical-return words on this one orientation from any fixed square row have only finitely many normalized rows. The result holds for any finite set of fixed real seeds. For represented $K$ inputs, exact forward reachability terminates.

**Proof.** Write $d=t-r>0$. Plus in (208.3) has $g=-t/3$, $x'=\min(x+t,1,y+d)$ and $y'=y$. For the incoming coordinate mean minus the outgoing coordinate mean, including the scalar gain, the zero-loss guards are precisely

$$
+:\ x\le y-r,\ x\le q;\qquad
-:\ x\le y-r,\ x\ge q.
\tag{208.4}
$$

They follow by substituting (208.3), as in §203.1. Each is a closed guard for its requested sign. At $x=q$ with separation, both signs are uncut and produce the distinct physical endpoints $1$ and $0$. Call the complement of a requested guard a strict cut.

An uncut step keeps $y$ fixed and translates $x$ by $t$ or $-q$. On the circle it is addition by irrational $t$, and every such starting phase lies in $[0,1-r]$. The backward translates of the open forbidden interval $(1-r,1)$ cover the circle; compactness gives a finite subcover. Consequently some finite $H$ bounds every consecutive uncut run from every real phase. The circle is used only for this hitting argument; physical endpoints are not identified.

Immediately after a strict plus cut, the active value is $1$ or $y+d$. A strict minus with $u\ge q$ must be coupling-cut and gives $y+d-1$ without changing $y$. If $u<q$ the active output is zero, expressed relative to the NEW parked coordinate. Thus every cut image has one of the forms $0,1,y+d,y+d-1$. Each later uncut suffix has length at most $H$ and adds only $t$ or $-q$. Include the seed and its bounded uncut translates. There is one finite set $C$ such that every reachable active value is $c$ or $y+c$, $c\in C$.

The parked value is nondecreasing and changes only on minus with $u<q$. If $u=y-r$, its new value is $q+r<1$. If $u=x=c$, the update is $y\mapsto\min(1,y+q-c)$, with $q-c>0$. If $u=x=y+c$, it is $y\mapsto\min(1,q-c)$. These formulas agree at ties. They give finitely many reset values and finitely many strictly positive constant increments. Between resets at most $\lfloor1/\delta\rfloor+1$ increments can occur, including a final cap, where $\delta$ is their positive minimum. Every reset again belongs to the same finite list. All reachable values are therefore bounded sums of a finite increment alphabet from finite seeds, with a possible cap at one. If there are no positive increments only the seeds and resets occur. Hence $y$ and $x$ are finite. Exact breadth-first expansion terminates on $K$ without needing to compute $H$; no algorithm on unrepresented real inputs is asserted. $\square$

**Theorem 208.2 (Finite optimized-horizon class at and above the mixed balance seam).** Suppose

$$
0<r_X<\theta_X<1,\quad \theta_X\text{ irrational},\quad
d=\theta_X-r_X>0,\quad0<\theta_Y<1,\quad
a=r_Y-\theta_Y\ge d.
\tag{208.5}
$$

From every independently prescribed/free pair of starts the six-edge core has finitely many actual normalized physical row states. Its finite duration-one weighted graph preserves every core word score and computes every original eleven-edge optimized horizon score, with both terminals free. For $K$ inputs this graph is constructible in finite time; its maximum reachable cycle mean is the original value in $K$, with an attaining eventual periodic Alice word and terminating closed $K$-threshold comparisons. No angular hypothesis $\theta_Y\ge d$ is needed.

**Proof.** If $a\ge1$, both $Y$ pairs reset to $C_Y=(0,1,0)$ by (208.3), including equality. Their gains, with incoming local parked value $v$, are $v-a-\theta_Y/3$ and that quantity minus $2/3$. Between these resets and $L$ there is only $X$, covered by Lemma 208.1 from finitely many seeds.

Now let $d\le a\le1$. Every $Y_-$ resets to $C_Y$ because $a\ge0$. After any $Y_+$ write the global phase as $(0,v,u)$. Formula (208.3), equivalently (207.1), gives

$$
v\ge a,\qquad 0\le u\le v-a\le1-a.
\tag{208.6}
$$

An $X_+$ pair has cap $u+d\le u+a\le v$ and $u+d\le1$, hence produces $(0,u+d,u)$ with gain $-\theta_X/3$. Further $X_+$ pairs fix it. An $X_-$ from either phase has $u_X=u-r_X\le1-d-r_X=1-\theta_X=q_X$, and produces the fixed seed $S_X=(0,0,1-d)$. At $a=d,u=1-d$ this includes the zero-normalization contact $u_X=q_X$.

After such an $X_+$ run the next $Y_+$ has its coupling cap winning since $u+d-a\le u<u+\theta_Y$. It produces

$$
P_a(z)=(0,z,z-a),\quad z=\max(u+d,a).
$$

It is fixed by further $Y_+$. From $P_a(z)$, an $X_+$ run and a $Y_+$ run therefore implement

$$
z\longmapsto\max(z-a+d,a),\qquad a\le z\le1.
\tag{208.7}
$$

For $a>d$ this subtracts $a-d$ until reaching $a$, with at most $\lceil(z-a)/(a-d)\rceil$ changing switch pairs. At $a=d$ it is the identity. Every such alternating plus segment is finite, including the closed boundary.

For completeness take zero, $C_Y,S_X$ and the finitely many literal square start seeds. Before the first $Y$ action, all $X$-only prefixes are finite by Lemma 208.1. Their first $Y_+$ images are finite. A same-axis $Y_+$ run holds its parked coordinate fixed after its first action and advances its active coordinate by $\theta_Y$ until the cap, so has finitely many phases. Once $X$ occurs, (208.6)–(208.7) apply. A $Y_-$, an $L$, or an $X_-$ following a $Y_+$ resets to the fixed seed list. This exhausts arbitrary core words and proves finite square reachability from every fixed finite seed list.

For an initial prescribed Bob vertex at Alice $A$, keep each first critical edge and its return literal; they supply finitely many square seeds. From Alice $B$, first apply its literal $R$. An initial $L$ resets immediately. Put a state at each actual normalized $A$ row and at each actual intermediate $B$ row. Each physical edge has duration one and weight equal to its native minimum increment. All states are legal terminals. The conditional recursion (208.2) proves, by induction, equality of graph path weight with the minimum over whole Bob paths for that exact core word, including singular starts and unmatched final critical edges. Free Alice start maximizes over the two roots.

Lemma 206.1 gives same-horizon preparation elimination. A charged preparation followed by $R$ is entrywise dominated by $LL$; a last unmatched preparation is dominated by $L$. The sufficient fee $3+\max_i(1-\theta_i)/3$ is below ten. Replacements preserve duration and initial vertices; only the final single replacement can change the free Alice terminal. Entrywise order propagates through arbitrary prefixes and suffixes, including singular rows. Original and core optimized scores are therefore equal at every horizon. This equality does not preserve each discarded word's score.

Let $\lambda$ be the maximum reachable cycle mean of the finite graph. Deleting cycles bounds any length-$n$ path by $n\lambda+O(1)$; a path to an attaining cycle and repetitions with a partial final cycle give the reverse bound at every sufficiently large $n$. All states being terminals removes any horizon congruence issue. Its attaining cycle spells one ordinary repeated Alice word. For finite square starts the score of every common suffix differs by at most their sup-norm distance, by monotonicity and additive equivariance. After finite singular prefixes, this and the legal common resets $L$ or $RL$ give the same asymptotic value at every start, as in Lemma 206.2. Fixed transients and partial periods cost $O(1)$.

Every row coordinate and edge gain stays in $K$ at field inputs. Exact forward expansion terminates by the finiteness proof, and finite cycle means and comparisons are exact field operations. Thus $V=\lambda\in K$, $V_n=nV+O(1)$, and closed thresholds terminate, including equality. The region is equivalently $r_X+r_Y\ge\theta_X+\theta_Y$ in this mixed quadrant; no general mixed no-mixing formula is asserted. $\square$

### 208.2. Dense physical core rows and deterministic word-score obstructions

For a word prefix $u$ from the actual free-start zero row, put $F(u)=\min T_u(0)$ and $G_u(w)=F(uw)-F(u)$ for legal continuations, including the empty suffix. We consider a single deterministic additive weighted automaton valid at all horizons, with actual Alice legality recorded. It may have state final outputs and arbitrary state potentials. Prefixes at the same state have the same normalized predicted residual, because their accumulated weights cancel. Exact preservation therefore permits only finitely many functions $G_u$. This restriction is stronger than preserving optimized horizons.

**Theorem 208.3 (Mixed-seam rotation and exact word-score obstruction).** Suppose $0<r_X<\theta_X<1$, $d=\theta_X-r_X$ is irrational, $a=r_Y-\theta_Y=0$ and $d\le\theta_Y<1$. From the actual free-start zero row, critical-return words reach a dense diagonal set $(0,x,x)$, $0\le x\le1$. There is no finite deterministic additive weighted automaton preserving every legal core word score. An actual infinite Alice word has physical rate $-(r_X+\theta_Y)/12$.

**Proof.** For diagonal input $(0,x,x)$, (208.3) gives

$$
\begin{array}{c|c|c}
\text{domain}&\text{literal word and output phase}&\text{gain}\\\hline
x\le1-d&X_+RY_+R:\ (0,x+d,x+d)&-(\theta_X+\theta_Y)/3\\
x\ge1-d&X_-RY_+R:\ (0,x+d-1,x+d-1)&(1-\theta_X-\theta_Y)/3.
\end{array}
\tag{208.8}
$$

For plus, $X$ caps at $x+d$ and $Y$ caps at its new parked value because $\theta_Y\ge d$. For minus, $u=x-r_X\ge q_X$, so $X$ gives $x+d-1$ without normalization loss and $Y$ caps there. Both requested words remain valid at $x=1-d$: their physical outputs are one and zero, respectively, with their distinct displayed scores.

Choose plus below $1-d$ and minus at or above it. From $x=0$ the phase is $\{kd\}$ after $k$ macros and the minus count is $\lfloor kd\rfloor$. The accumulated raw minimum is

$$
-k(\theta_X+\theta_Y)/3+\lfloor kd\rfloor/3.
\tag{208.9}
$$

Irrational rotation gives density. Each macro has four physical edges, so the rate is $-(\theta_X+\theta_Y-d)/12=-(r_X+\theta_Y)/12$. Partial macros have bounded cost, giving the same rate at every physical horizon. This recursively described itinerary specifies one whole infinite Alice word using its computable prefix rows; it observes no realized Bob walk.

For infinitely many reachable $0<x<1-d$, the common two-edge suffix $X_-R$ has normalized score

$$
q_X/3-(1-d-x).
\tag{208.10}
$$

It is strictly increasing in $x$. The empty suffix fixes any residual offset, and (208.10) distinguishes these infinitely many functions $G_u$. Thus a finite deterministic automaton cannot preserve all core word scores. $\square$

**Theorem 208.4 (Strict positive strip, four/six-edge physical rate and state lower bound).** Put $t=\theta_X$, $q=1-t$ and $d=t-r_X$. Suppose

$$
0<r_X<t<1,\quad 0<a=r_Y-\theta_Y<d,\quad
e=d-a\in(0,q),\quad0<\theta_Y<1,\quad\theta_Y\ge e,\quad e/q\notin\mathbb Q.
\tag{208.11}
$$

The actual core rows reachable from free-start zero have closure containing

$$
L_a(z)=(0,z,z-a),\qquad t\le z\le1.
\tag{208.12}
$$

No finite deterministic additive weighted automaton preserves every core word score. If such an automaton approximates the absolute score of every finite word within $\varepsilon>0$, its number of states is at least $\lceil(q-e)/(4\varepsilon)\rceil$. One actual Alice itinerary gives the physical lower witness

$$
\lambda=-\frac{t+\theta_Y-e}{3(4+2e/q)}\le V.
\tag{208.13}
$$

The inequalities allow the angular contact $\theta_Y=e$. They do not claim an obstruction for the entire interval $0<a<d$ without the other hypotheses.

**Proof.** The literal $Y_+R$ from zero gives $L_a(a)$ with scalar gain $-a-\theta_Y/3$. On $a\le z\le1-e$, the short word $U=X_+RY_+R$ has output $L_a(z+e)$ and gain $-(t+\theta_Y)/3$. Indeed $X_+$ caps at $z-a+d=z+e\le1$. Then $Y$ has old active $z-a$ and parked $z+e$; its coupling cap $z+e-a$ wins since $e\le\theta_Y$. Its parked value is at least $a$, so there is no lower normalization correction.

On $1-e\le z\le1$, the long word $D=X_-RX_+RY_+R$ has output $L_a(z+e-q)$ and gain $(q-t-\theta_Y)/3$. The first $X_-$ sees $u=z-a-r_X\ge q$ and gives active $z+e-1\in[0,e]$ and unchanged parked $z-a$, with gain $q/3$. Since $e<q$, the next $X_+$ is uncut: its active input is below both $q$ and $z-a-r_X$, the latter comparison following from $t<1$. Its output active value is $z+e-q$, with gain $-t/3$. This value is at least $t>a$. On $Y$ the coupling cap wins since $z+e-q-a\le z-a+\theta_Y$, again following from $e\le\theta_Y$, and its gain is $-\theta_Y/3$. At $z=1-e$ both words are physical: the short output is $L_a(1)$ and the long output is $L_a(t)$. No endpoint identification is made.

Starting from $z=a$, short steps enter $[t,1)$ after exactly

$$
m_e=\left\lceil\frac{t-a}{e}\right\rceil
\tag{208.14}
$$

steps. Before entry $z<t<1-e$, so these steps are allowed, and the first entering phase is less than $t+e<1$. On $[t,1)$ choose $U$ for $z<1-e$ and $D$ otherwise. In the circle coordinate $(z-t)/q$ this is addition by irrational $e/q$. Its actual row phases are dense in (208.12), retaining physical endpoints only in the closure. In particular there are infinitely many phases in $t<z<1-e$.

For those phases the common suffix $X_-R$ has gain

$$
q/3-(q-z+a+r_X),
\tag{208.15}
$$

a strictly increasing function of $z$. The empty suffix and (208.15) give the exact residual obstruction as in Theorem 208.3.

For approximate preservation write $\widehat F$ for the automaton's score. For each prefix, $\widehat F(uw)-\widehat F(u)$ differs from $G_u(w)$ by at most $2\varepsilon$. Prefixes assigned to one state therefore have true residuals differing by at most $4\varepsilon$. Equation (208.15) says that the associated phases at that state have diameter at most $4\varepsilon$. Finitely many closed intervals of those diameters must cover the closure of the dense phase set in $(t,1-e)$, an interval of length $q-e$. Their total length is at least $q-e$, proving the stated lower bound. Final outputs or state potentials cancel in the same subtraction.

Let $z_0\in[t,1)$ be the first phase after entry and $\eta=(z_0-t)/q$. After $k$ subsequent macros the long count is

$$
N_k=\lfloor\eta+ke/q\rfloor,
\quad n_k=4k+2N_k,
\quad H_k=-k(t+\theta_Y)/3+qN_k/3.
\tag{208.16}
$$

The finite entry word adds only a constant. Since $N_k-ke/q$ is uniformly bounded by one, both $n_k-k(4+2e/q)$ and $H_k+k(t+\theta_Y-e)/3$ are bounded. Their quotient gives (208.13), with $H_k-\lambda n_k=O(1)$. Between consecutive boundaries use at most five more edges of the same legal itinerary. Finite physical matrices and square boundary rows bound all such fragments uniformly. Thus the witness has this rate at every horizon; maximizing can only increase it. All responses remain whole offline Bob paths. $\square$

**Proposition 208.5 (Restricted pressure in physical time).** Under (208.11), let $\mathcal L_n$ be the distinct length-$n$ physical edge words appearing in the two-sided rotation itineraries of Theorem 208.4 for all starting phases in $[t,1)$. For each occurrence use its associated native conditional row, including the appropriate within-macro Alice vertex, normalized by its minimum. If a word has several associated phases, define $H(w)$ as the supremum of its scores over them. Then

$$
\#\mathcal L_n=O(n^2),\qquad
H(w)=\lambda n+O(1)\ \text{uniformly},\qquad
\lim_{n\to\infty}\frac1n\log\sum_{w\in\mathcal L_n}e^{bH(w)}=b\lambda
\tag{208.17}
$$

for every real $b$. This language has zero topological entropy. This is its restricted pressure, not a formula for the fully optimized game's pressure.

**Proof.** The rotation count over any $k$ consecutive macros differs from $ke/q$ by at most one, uniformly in initial phase. Equation (208.16) therefore gives the uniform bounded score discrepancy on complete macro blocks. Any physical window differs from such a block by initial and terminal fragments of at most five edges each. The boundary rows lie in a compact square, and the finite set of finite matrices bounds the normalized intermediate rows and fragment scores. Applying monotonicity and additive equivariance gives a uniform $O(1)$ discrepancy for the window as well. Taking a supremum over associated phases preserves that bound.

For $k$ macros the binary branch word is constant on the intervals cut by the at most $2k$ preimages of the two partition endpoints. There are $O(k)$ possibilities, including the prescribed contact convention. At physical length $n$, the number of whole macros ranges over $O(n)$ possibilities. There are at most six choices for each initial or terminal cut position. Hence $\#\mathcal L_n=O(n^2)$. It is nonzero at every $n$. For any real $b$, every summand lies between $\exp(b\lambda n-|b|C)$ and $\exp(b\lambda n+|b|C)$ for one constant $C$. The logarithm divided by $n$ tends to $b\lambda$ because $\log\#\mathcal L_n/n\to0$. At $b=0$ this also proves the entropy assertion. $\square$

**Proposition 208.6 (Discontinuous infinite-horizon core reachability at mixed balance).** Fix $0<r_X<t<1$ with irrational $t$, put $d=t-r_X$, and fix $d<\theta_Y<1$. Let $\mathcal R_a$ be the closure of all normalized core rows at Alice $A$ reachable from the fixed free-start zero row, over arbitrary physical horizons. As $a\uparrow d$ along $e=d-a>0$ with $e<q$ and irrational $e/q$, these compact sets fail to converge to $\mathcal R_d$ in Hausdorff distance. For every fixed finite horizon bound the corresponding reachable sets do converge. The entry delay (208.14) is of order $1/e$.

**Proof.** By Theorem 208.2, $S_0=\mathcal R_d$ is finite. For each approaching parameter, Theorem 208.4 puts the entire segment $L_a([t,1])$ in $\mathcal R_a$. Choose an interior $z_*$ with $L_d(z_*)\notin S_0$, possible since the segment is nontrivial and $S_0$ finite. Its distance $\delta>0$ from $S_0$ in the sup norm is positive. Since $L_a(z_*)\to L_d(z_*)$, the directed distance from $\mathcal R_a$ to $S_0$ is at least $\delta/2$ for every sufficiently close parameter, and so is the Hausdorff distance. All these $A$ rows are square, hence their closures are compact.

At any fixed horizon bound there are finitely many physical words. Each finite min-plus update and subsequent minimum normalization depends continuously on the entries. Matching the same word at nearby parameters proves Hausdorff convergence of the finite sets, including singular prescribed initial rows after their first action. Thus the failure concerns unbounded time. Finally $t-a=r_X+e$ in (208.14), with fixed $r_X>0$, giving entry delay asymptotic to $r_X/e$. $\square$

### 208.3. Preparation closure, exact value scope, credit and replay

The full original preparation closure is different from the optimum-preserving core. If both angles are irrational, independently chosen balanced preparation counts $j,k\in\{0,\ldots,m\}$, each padded separately by $U_IR$, give at the common physical time $1+4m$ the actual rows

$$
(-1-20m)\mathbf1+c(\{j\theta_X\},\{k\theta_Y\}),\qquad
c(x,y)=(-(x+y),2x-y,2y-x)/3.
\tag{208.18}
$$

This is the original construction of §§203 and 206; the preparations do not depend on the critical tolls. Minimum-normalizing gives $(0,x,y)$. There are $(m+1)^2$ distinct rows and their union is dense in the full square. Irrationality is required separately for each angle; no independence of a simultaneous common-clock orbit is assumed. An $L$ or $RL$ prefix handles prescribed starts. The set of finite-word rows itself is countable; these dimension statements concern its closure.

Even throughout Theorem 208.2's finite mixed class, a finite deterministic quotient preserving every ORIGINAL word score would be false. Preparations with varying $X$ count and zero $Y$ count give dense $(0,x,0)$ phases because $\theta_X$ is irrational. For $0<x<\min(a,1)$ the literal suffix $Y_+R$ has score $x-a-\theta_Y/3$ by (208.3), distinguishing infinitely many residuals. Thus the finite original optimized-horizon graph is obtained after same-horizon domination, not by making all original rows finite. The core obstructions of Theorems 208.3–208.4 are stronger because they use no preparations.

A finite word tree always evaluates a fixed horizon. The original three-state Bob min-plus machine already gives a finite NONDETERMINISTIC evaluator, with Alice legality also recorded. Neither residual obstruction excludes such a machine, exact dynamic programming, a finite quotient preserving only optimized scores, field membership of a value, or unrestricted pure value computation by some other method. In particular pure $X$ has a finite exact graph by Lemma 208.1 and pure above-angle $Y$ by §207; these computations survive the mixed all-word obstruction.

A strict physical field fixture is

$$
\theta_X=\sqrt2/2,\quad r_X=\sqrt2/4,\quad
\theta_Y=\sqrt2/3,\quad r_Y=\sqrt2/3+1/8.
\tag{208.19}
$$

Here $a=1/8$, $e=\sqrt2/4-1/8\in(0,q)$ and $\theta_Y>e$. Rational and $\sqrt2$ coefficient comparison proves $e/q$ irrational. At the mixed seam take the same angles and $a=0$. The seam witness need not optimize: for this fixture the pure six-edge period $(X_-R)(X_+R)(X_-R)$ has eigenrow $(0,d,1)$ and physical rate $1/9-\sqrt2/12$, strictly above the seam rate. The exact replay also checks it exceeds (208.13) at (208.19). The eigenrow need not be physically reachable: nonexpansiveness transfers its repeated-word rate to the actual zero row after bounded discrepancy. No universal mixed no-mixing theorem or exact small-strip value formula is asserted.

The [original mixed-axis draft](../../../replay/q61-mixed/author/mixed-reset-axis.txt), [seam draft](../../../replay/q61-mixed/author/mixed-seam-rotation.txt) and [positive-excess draft](../../../replay/q61-mixed/author/mixed-positive-excess-rotation.txt) retain their author bytes. The [separate mixed audit](../../../replay/q61-mixed/independent/audit.txt) supplies the finite extension $a\ge d$ and the essential original/core scope correction. Its [independent exact checker](../../../replay/q61-mixed/independent/independent_check.py) imports no supplied checker and separately expands all physical costs. It checks five finite graph fixtures, literal original horizons for all eight start roots, exact feasible cycle potentials and attaining cycles, whole offline Bob responses, seam contacts and the common-time preparation grid. Its audited source pin was `09c8d757e653656ade1402a163469f97f895b2de`; the relevant §§203 and 206 are unchanged at this section's fixed pin.

The research author supplied the mixed high-reset proof and the seam/positive-strip rotation, approximate-state, pressure and reachability-discontinuity arguments. The separate mixed reviewer independently checked the earlier high-reset and seam arguments and originated the broader finite-band proof; that review did not audit the later positive-strip draft. This publication owner separately audited the latter's literal four/six-edge identities, contacts, normalized residual bound, physical duration, pressure language and order of limits, and supplied a [separate physical-matrix checker](../../../replay/q61-mixed/publication/mixed_positive_check.py) importing neither earlier checker. It also checks the angular equality $\theta_Y=e$, irrational parameters approaching $a=d$, exact wrap counts and bounded rate discrepancy, and all $3^7$ whole Bob paths for a six-edge contact. This is serial reuse and independent implementation, without a claim of an additional blind review.

All executable sources, captured outputs, exact data and hashes are linked by [provenance](../../../replay/q61-mixed/provenance.json). From the replay bundle run, with Python 3 standard library and assertions enabled:

```sh
python3 -B author/mixed_checks.py
python3 -B author/positive_excess_check.py
python3 -B independent/independent_check.py
python3 -B publication/mixed_positive_check.py
```

These exact finite checks supplement the universal proofs above. The earlier min-plus row/reset framework, §203's closed guards and last-cut forms, §206's physical conventions and preparation elimination, and §207's above-angle maps retain their original credit. The new results are repository-derived mathematical deductions; no exhaustive external priority claim, Lean/kernel verification or frozen acceptance is asserted. The residual unclassified part of $0<a<d$, general unequal-toll mixed optimization and unrestricted primitive-graph Q6.1/Q6.2 remain open here.

## 追加锚（本行以下为增补区）
