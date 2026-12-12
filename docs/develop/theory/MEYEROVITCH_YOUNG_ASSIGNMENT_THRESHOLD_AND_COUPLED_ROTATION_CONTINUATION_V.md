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

## 209. Exact optimized rates across a full-dimensional mixed seam and a dense positive strip

This append is prepared against the common Theory revision
`128731aaafb1d3cf8100a0767498d4d5475dc534`, including §§203–208.
It uses the literal physical game of §206.1 and §208.1. The raw-column
method belongs to §§203–205, the same-horizon preparation elimination to
Lemma 206.1, and the dense core rotation and the six-edge lower witness
to §208. The additions are all-mixed-word upper certificates matching
that lower witness on explicit parameter regions. They include a
full-dimensional narrow box crossing the actual seam, a stronger
fixed-angle slice, and a broader angular box with a closed affine toll floor.

Meyerovitch and Young, *Rationality and computability of the covering
radius for sofic shifts*, [arXiv:2603.21449v1, §4, displayed game before
(6)](https://arxiv.org/html/2603.21449v1#S4.E6), define

$$
V_n(G,H,P)=\max_{p\in\mathcal W_n(H)}\min_{q\in\mathcal W_n(G)}
                 \sum_{i=1}^n P(q_i,p_i),\qquad
V(G,H,P)=\lim_{n\to\infty}V_n(G,H,P)/n.
$$

Thus Alice chooses one whole walk before Bob chooses one whole responding
walk. The displayed formula fixes Bob in $G$, resolving the adjacent
prose's $H/H$ typo. Their [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)
asks for exact finite-time output and membership in $K=\mathbb Q(\sqrt2)$
for arbitrary primitive graph pairs. The theorem below answers these
requests on the stated family. General Q6.1 and Q6.2 remain open here.

### 209.1. Three closed value regions and the original physical game

**Theorem 209.1 (A full-dimensional exact-value box across the mixed seam).**
Keep all eleven original edges and all nine Bob transitions of §208.1.
Write $t=\theta_X$, $r=r_X$, $b=\theta_Y$, $a=r_Y-b$. Suppose

$$
 \frac7{10}\le t\le\frac{17}{24},\qquad
 \frac7{20}\le r\le\frac38,\qquad
 \frac{471}{1000}\le b\le\frac{59}{125},\qquad a\ge-\frac1{16}.
$$

For every independently prescribed or free Alice/Bob start and free
terminals, the optimized value is $V=V_X=\tau=1/9-t/6$ and every
original or preparation-free physical horizon obeys
$n\tau-5\le H_n\le n\tau+1/2$. The actual words $LP^\infty$ from
$A$ and $RLP^\infty$ from $B$, with $P=X_-RX_+RX_-R$, attain the rate.
In $V_X$ only Alice's critical choices are restricted to X; all Bob
transitions, original preparations and the loop remain available.
The theorem holds for real parameters and includes both $a=-1/16$ and
$a=0$. At represented $K$ inputs it gives exact finite-time output and
terminating closed value-threshold comparison. Its proof is the ten-column
certificate in §209.3 and the common physical proof in §§209.4–209.5.

**Theorem 209.2 (A broader angular box at the closed affine toll floor).**
Write $t=\theta_X$, $r=r_X$, $b=\theta_Y$, $a=r_Y-\theta_Y$, and suppose

$$
\frac7{10}\le t\le\frac{17}{24},\qquad
\frac7{20}\le r\le\frac38,\qquad
\frac9{20}\le b\le\frac12,\qquad
 a\ge f(t,b):=\max\left(\frac{2(t-b)}3-\frac19,\ t-\frac23\right).
\tag{209.1}
$$

Keep all eleven original edges, their original costs and all nine Bob
transitions. For every independently prescribed or free Alice/Bob start,
with both terminals free, the original optimized physical value and the
X-only critical value satisfy

$$
 V=V_X=\tau:=\frac19-\frac t6.
\tag{209.2}
$$

In the X restriction only Alice's critical edges are restricted; Bob's
whole graph, the loop and all original preparations remain available.
For every integer physical horizon $n\ge0$, the optimized total scores
$H_n$ in either original game, and in their preparation-free cores, obey

$$
 n\tau-5\le H_n\le n\tau+\frac12.
\tag{209.3}
$$

The fixed six-edge physical period

$$
 P=X_-RX_+RX_-R
\tag{209.4}
$$

attains the rate after $L$ from Alice $A$, or $RL$ from Alice $B$.
There is no upper bound on $a$. The constant floor $a\ge11/180$ is a
sufficient uniform specialization, improving the ancestor's $1/15$.
All claims hold for real inputs in (209.1); for $K$ inputs, (209.2) is a
finite-time exact output in $K$, and comparison with any closed threshold
$z\in K$ is the terminating field comparison $1/9-t/6\ge z$, including
equality. This theorem does not assert an exact finite-horizon quotient.

**Theorem 209.3 (Stronger endpoint on the fixed angular slice).**
At $t=\sqrt2/2$, $r=\sqrt2/4$, $b=\sqrt2/3$, the same exact rate,
all-start bounds, attaining period and closed threshold conclusions hold
for EVERY real $a\ge-1/8$. In particular $V=1/9-\sqrt2/12$.
This is an extension of Theorem 209.1 in the $a$ direction at this fixed
triple, including $a=-1/8$ and every positive excess, with no upper toll
bound. The eleven fixed columns in §209.3 and the same common physical
proof establish the claim. It is a sufficient slice, without maximality
asserted.

For clarity, recall every physical cost. With local coordinates
$(0,\mathrm{active},\mathrm{parked})$, angle $u$, toll $v$, and $h=u$
or $u-1$, use

$$
 C_v(h)=\begin{pmatrix}0&\min(1,1-h)&1\\
 -\max(0,-h)&0&1\\0&-v&0\end{pmatrix},\qquad
 M(h)_{ij}=C_v(h)_{ij}+(-h,2h,-h)_j/3.
\tag{209.5}
$$

For $X$ take $(u,v)=(t,r)$. For $Y$ take $(u,v)=(b,b+a)$ and exchange
indices $1,2$ in both rows and columns, including the shifts. Retain

$$
 R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
$$

Alice's four critical edges go $A\to B$, $R$ goes $B\to A$, and $L$
goes $A\to A$. Each of four preparations replaces $-v$ in (209.5) by
$1$ and subtracts $10$ from every entry. The fifth is $U_I=R-10:A\to B$.
All edges have duration one. The core removes just those five preparations.
Alice's adjacencies are $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$
and $\left(\begin{smallmatrix}1&4\\1&0\end{smallmatrix}\right)$; their
squares and Bob's adjacency are positive. These are actual primitive graph
inputs to the original question.

For an incoming conditional Bob row $S$, put

$$
 T_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad F(w;S)=\min_jT_w(S)_j.
\tag{209.6}
$$

Use $S=(0,0,0)$ for free Bob start, and one zero with two $+\infty$
entries for a prescribed start. A row is called nonempty when at least
one entry is finite. Splitting a whole Bob response at its last physical
edge proves (209.6). No intermediate boundary restarts Bob or supplies
Alice with a realized Bob endpoint. The maps preserve order and commute
with common scalar additions. Directly, $R$ preserves the minimum and
sends a nonempty row to $s\mathbf1+(0,x,y)$, $0\le x,y\le1$, with
$s=\min S$. Also $T_L(S)=(\min S-1)\mathbf1$.

The preparation argument is exactly Lemma 206.1, with a loose bound
sufficient here. Every uncharged preparation entry is less than $2$,
so every charged one is less than $-8$. Choosing the zero diagonal entry
of $R$ shows that its preparation-return product is entrywise at most
$-8$, hence is dominated by $L\otimes L$, the constant $-2$ matrix.
A final unmatched preparation is dominated by $L$, the constant $-1$
matrix. Pair replacements preserve physical duration and endpoints;
the final single replacement changes only the free Alice terminal.
Entrywise order propagates through arbitrary prefixes and suffixes,
including singular starts. Therefore original and core optimized scores
agree at exactly the same horizons and starts. This also applies under
the X restriction. No discarded word's individual score is identified
with its replacement's score.

### 209.2. Six columns and a universal whole-pair certificate

Put $\rho=2\tau=2/9-t/3$. In the following columns use the ACTUAL $a$:

$$
\begin{aligned}
c_0&=(0,0,0),\\
c_1&=(1/9,\ t-8/9,\ t-r-8/9),\\
c_2&=(1/9+(t-b)/3,\ (t-b)/3-a-8/9,\ (t+2b)/3-8/9),\\
c_3&=(2/9,\ 2t-16/9,\ 2t-r-16/9),\\
c_4&=(2/9+2(t-b)/3-a,\ (2t+b)/3-a-16/9,\ (2t+4b)/3-16/9),\\
c_5&=(1/3,\ 3t-8/3,\ 3t-r-8/3).
\end{aligned}
\tag{209.7}
$$

For $A_e=M_e\otimes R$ the dominator and whole-path tables are below,
in critical-edge order $X_+,X_-,Y_+,Y_-$. A code $kl$ means that a source
coordinate $i$ uses the WHOLE two-edge Bob path $i\to k\to l$. Each cell
lists its codes for $i=0,1,2$ in that order.

```text
j    D_X+ D_X- D_Y+ D_Y-
0      0    1    0    2
1      0    3    0    3
2      0    0    0    4
3      0    5    2    0
4      0    0    0    0
5      0    3    0    0

j       X+          X-          Y+          Y-
0    00/00/00    00/00/10    00/20/00    00/20/00
1    00/00/22    00/11/11    00/22/22    22/22/22
2    01/11/11    11/11/11    01/11/01    01/22/22
3    00/00/22    00/11/11    00/22/22    22/22/22
4    01/11/11    11/11/11    01/11/01    01/22/22
5    02/02/22    02/11/11    02/22/22    22/22/22
```

For each of these 72 paths form the affine slack

$$
 s_{jei}=\rho+(c_{D_e(j)})_i-M_e(i,k)-R(k,l)-(c_j)_l.
\tag{209.8}
$$

Write $f_1=2(t-b)/3-1/9$, $f_2=t-2/3$. Direct substitution gives
46 slacks independent of $a$, and 26 with coefficient $1$ in $a$.
Every independent slack is nonnegative on the three-dimensional box.
For 25 of the remaining slacks, substitution $a=f_1$ is nonnegative
on the box. The sole exception is $(j,e,i)=(4,Y_-,0)$, for which
$s=a-f_2$. In particular

$$
 s_{2,Y_+,0}=s_{2,Y_+,2}=a-f_1,\qquad s_{4,Y_-,0}=a-f_2.
\tag{209.9}
$$

Here is a complete finite certificate for the other signs: the following
triples are the minima over the eight rational box vertices of each
affine slack after the indicated supporting substitution. Use $a=0$ for
an $a$-independent slack, $a=f_1$ for a coefficient-one slack, and $a=f_2$
only for $(4,Y_-,0)$. Each cell lists minima for sources $0,1,2$.

```text
j         X+                      X-                     Y+                       Y-
0   (2/9,2/9,2/9)             (0,0,0)            (49/360,8/45,49/360)           (0,0,0)
1   (1/9,1/9,271/360)         (0,0,0)            (1/40,32/45,11/60)           (13/180,181/180,2/15)
2   (1/15,13/36,32/45)        (1/36,37/36,62/45) (0,1,0)                      (0,0,0)
3   (0,0,14/15)               (0,0,0)            (1/9,2/45,2/45)              (11/360,187/120,371/360)
4   (7/18,49/72,371/360)      (25/72,97/72,611/360) (23/72,95/72,23/72)       (0,107/72,23/24)
5   (41/360,41/360,401/360)   (1/360,13/36,13/36) (1/36,193/180,49/90)        (19/90,313/180,109/90)
```

The vertices are
$\{7/10,17/24\}\times\{7/20,3/8\}\times\{9/20,1/2\}$.
After each supporting substitution its slack is affine, so vertex
nonnegativity proves nonnegativity throughout the box. The actual
$a\ge\max(f_1,f_2)$ is at least that slack's supporting floor, and all
$a$ coefficients are nonnegative. Consequently all 72 slacks are
nonnegative on the UNBOUNDED region (209.1), including both facets and
their switching line $3t+6b=5$. This argument does not sample the
piecewise-affine maximum floor at the box vertices and infer an invalid
interior bound. It proves each supporting affine inequality first.
Equations (209.9) also show why strict slack margins cannot be required
at the closed boundary. These are sufficient conditions for this
specified path certificate, with no claim of an optimal parameter domain
for other paths, potentials or value arguments.

A native minimum is at most the specified whole-path cost, so (209.8)
proves the 24 componentwise inequalities

$$
 A_ec_j\le\rho\mathbf1+c_{D_e(j)}.
\tag{209.10}
$$

The paths need not minimize throughout the region. This avoids inferring
an upper bound on a concave minimum from vertex samples. Every column
entry is at most $1/3$: check the affine entries at $a=f_1$ on the eight
vertices, then use their nonpositive coefficients in $a$. The third
coordinate of each nonzero column is strictly negative there and remains
so. Thus, for every nonempty finite or singular row,

$$
 \min S\le\mathcal H(S):=\max_{0\le j\le5}\min_i(S_i+(c_j)_i)
       \le\min S+1/3,\qquad \mathcal H(0)=0.
\tag{209.11}
$$

Associativity of finite minima and row/column duality yield

$$
\begin{aligned}
\mathcal H(T_{eR}(S))
 &=\max_j\min_i(S_i+(A_ec_j)_i)\\
 &\le\rho+\max_j\min_i(S_i+(c_{D_e(j)})_i)
 \le\rho+\mathcal H(S).
\end{aligned}
\tag{209.12}
$$

This remains valid for singular starts, with no subtraction of infinities.
Iteration bounds EVERY critical word of $k$ pairs by
$F(w;S)\le k\rho+\mathcal H(S)$, allowing arbitrary signs, axis switches
and lengths. It is an all-word induction, not a bounded orbit search.
Also $f_2\ge1/30>0$ and both $f_1,f_2\le11/180$ on the box, proving
the uniform specialization in Theorem 209.2.

### 209.3. Two fixed-base certificates through the seam

For Theorem 209.1 set $a_0=-1/16$ and keep the following ten columns
FIXED in $a$. A coordinate displayed as $(p_0,p_t,p_r,p_b)$ means
$p_0+p_tt+p_rr+p_bb$; the three coordinates of each row follow global
Bob order $0,1,2$.

```text
0  (0,0,0,0)  (0,0,0,0)  (0,0,0,0)
1  (1/9,0,0,0)  (-8/9,1,0,0)  (-8/9,1,-1,0)
2  (1/9,1/3,0,-1/3)  (-119/144,1/3,0,-1/3)  (-8/9,1/3,0,2/3)
3  (2/9,0,0,0)  (-16/9,2,0,0)  (-16/9,2,-1,0)
4  (-1/9,2/3,0,-2/3)  (-151/144,2/3,0,-2/3)  (-10/9,2/3,0,4/3)
5  (-7/9,2/3,0,4/3)  (-247/144,2/3,0,1/3)  (-16/9,2/3,0,4/3)
6  (1/3,0,0,0)  (-8/3,3,0,0)  (-8/3,3,-1,0)
7  (0,1,0,-1)  (-31/16,1,0,1)  (-2,1,0,2)
8  (-2/9,4/3,0,-4/3)  (-311/144,4/3,0,2/3)  (-20/9,4/3,0,8/3)
9  (-1/9,5/3,0,-5/3)  (-439/144,5/3,0,7/3)  (-28/9,5/3,0,10/3)
```

The next table gives the four dominators followed by four whole-path
cells, in $X_+,X_-,Y_+,Y_-$ order. The path coding is that of §209.2.

```text
j   dominators     X+          X-          Y+          Y-
0   0 1 0 2    00/00/00  00/00/10  00/00/00  00/20/00
1   0 3 0 2    00/00/00  00/11/11  00/00/00  22/22/22
2   0 1 4 5    00/00/00  11/11/11  00/11/22  22/22/22
3   0 6 2 0    00/00/00  00/11/11  00/22/22  22/11/00
4   0 0 0 7    00/00/00  11/00/10  00/00/00  00/22/22
5   0 0 0 0    01/01/01  11/01/10  01/01/01  22/11/00
6   0 3 0 0    02/02/02  02/11/11  02/02/02  22/11/00
7   1 1 8 5    00/11/11  11/11/11  00/11/22  22/22/22
8   0 0 0 9    00/00/00  11/00/10  00/00/00  00/22/22
9   1 1 8 5    00/11/11  11/11/11  01/11/22  22/22/22
```

For each $j,e,i$ substitute these columns and paths into (209.8), with
$a=a_0$. Since each angle is strictly between zero and one, a fixed
critical sign has affine physical entries on the entire box. All 120
specified path slacks are therefore affine in $(t,r,b)$. At the eight
vertices

$$
 \{7/10,17/24\}\times\{7/20,3/8\}\times\{471/1000,59/125\},
$$

the 960 rational comparisons are nonnegative. The standalone static
replay expands every physical entry separately and verifies these
comparisons. The zero column is present, every coordinate is at most
$1/3$ at the vertices, and every nonzero column's third coordinate is
strictly negative there. Affine interpolation proves all these properties
throughout the box. Thus (209.10)–(209.12) hold with this ten-column list
at $a_0$.

Increasing $a$ decreases just the coupling entry in each critical Y
matrix. All other matrices and these columns stay fixed. Min-plus order
therefore preserves the SAME componentwise inequalities for every
$a\ge a_0$, including equality and passage through zero. No above-angle
row formula, positive-excess assumption, finite core quotient or
reachability hypothesis is used. In particular $b+a\ge471/1000-1/16>0$
even at the negative endpoint. The only angle bounds needed for the
physical proof below also hold in this narrow box.

For Theorem 209.3 use $a_0=-1/8$ at the fixed angular triple. Here a
coordinate pair $(p,q)$ means the EXACT field element $p+q\sqrt2$.
The eleven fixed columns and their dominators are

```text
j        coordinate 0          coordinate 1          coordinate 2
0  (0,0)  (0,0)  (0,0)
1  (-1/9,1/9)  (-71/72,1/9)  (-10/9,7/9)
2  (-2/9,2/9)  (-151/72,8/9)  (-20/9,14/9)
3  (1/9,0)  (-8/9,1/2)  (-8/9,1/4)
4  (-1/3,1/3)  (-77/24,5/3)  (-10/3,7/3)
5  (1/9,1/18)  (-55/72,1/18)  (-8/9,7/18)
6  (2/9,0)  (-16/9,1)  (-16/9,3/4)
7  (0,1/6)  (-15/8,5/6)  (-2,7/6)
8  (-1/9,5/18)  (-215/72,29/18)  (-28/9,35/18)
9  (-2/9,7/18)  (-295/72,43/18)  (-38/9,49/18)
10  (1/3,0)  (-8/3,3/2)  (-8/3,5/4)

j   D_X+ D_X- D_Y+ D_Y-
0   0 3 0 5
1   0 0 0 7
2   0 0 0 8
3   0 6 0 4
4   0 0 0 9
5   0 4 1 9
6   0 10 5 0
7   3 4 2 9
8   3 3 4 9
9   3 3 4 9
10   0 6 0 0
```

For every displayed column and edge compute all three entries of

$$
 (A_ec_j)_i=\min_{k,l}(M_e(i,k)+R(k,l)+(c_j)_l)
$$

at this fixed base. Direct ordered-$K$ comparison gives all 44
componentwise inequalities (209.10), including all 132 coordinate
comparisons. The static replay uses rational sign tests and rational
squares with known signs, with no numerical tolerance or discovery
iteration. It also checks the zero column, the bound $1/3$ and strictly
negative third coordinates of the other columns. The fixed potential
therefore satisfies (209.11)–(209.12). The same entrywise monotonicity
extends it to EVERY real $a\ge-1/8$, including the negative endpoint.
Here $b-1/8>0$. As in the box, the lower bound uses only X and is unchanged.
These are finite certificates of the optimized value; they do not
assert finiteness of the actual conditional-row orbit.

### 209.4. Loops, all starts and exact physical horizons

For each of the three column lists, the reset and (209.11) give
$\mathcal H(T_L(S))=\min S-1\le\mathcal H(S)-1$.
An $A$-to-$A$ core word with $k$ critical pairs and $l$ loops therefore has

$$
 F(w;S)\le 2k\tau-l+\mathcal H(S)
          \le(2k+l)\tau+\mathcal H(S),
\tag{209.13}
$$

because $\tau\ge-1$. If a critical edge is unmatched at the end, append
its legal $R$ hypothetically. The terminal minimum is unchanged; the
completed word has one more physical edge. Its bound is
$(n+1)\tau+\mathcal H(S)\le n\tau+\mathcal H(S)$ because $\tau\le0$.
The estimate is therefore valid at the original odd or even horizon,
without changing the optimization's free-terminal convention.

Every prescribed/free Bob root has $\min S=0$, so $\mathcal H(S)\le1/3$.
For Alice $A$ this gives $H_n\le n\tau+1/3$. From Alice $B$, for
$n\ge1$, the mandatory initial $R$ has minimum gain zero; its row still
has $\mathcal H\le1/3$, so
$H_n\le(n-1)\tau+1/3$. On all three stated regions,
$-1/144\le\tau\le-1/180$. Hence both upper bounds are below
$n\tau+1/2$. Horizon zero has score zero. Free Alice start takes the
maximum of the two prescribed-start optima after each whole-word Bob
minimum, and satisfies the same bound. Same-horizon preparation
elimination extends it to the full original eleven-edge game.

### 209.5. Attaining six-edge period against whole Bob walks

Set $q=1-t$, $d=t-r$ and $C=(0,d,1)$. The box gives $d>q>0$,
$3t-r-1<1$, and $3t\ge2$. The literal pair-boundary active coordinates
under (209.4) are

$$
 d\longmapsto d-q\longmapsto 3t-r-1\longmapsto d,
\tag{209.14}
$$

with parked coordinate one throughout; the gains are $q/3,-t/3,q/3$.
For the first minus, $\min(d,1-r)=d\ge q$. The plus does not cap at one,
since $3t-r-1<1$. At the last minus, $3t-r-1\ge1-r$ because $3t\ge2$,
so the coupling minimum returns $d$. All comparisons retain ties.
At the six individual physical edges an attaining predecessor triple
is, in order,
$(0,1,0),(0,1,0),(0,1,0),(0,1,0),(0,2,0),(0,1,0)$.
All their competing predecessor differences are affine and nonnegative
at the eight vertices, giving 432 exact comparisons. Thus the SIX
physical matrices, with every Bob competitor retained, satisfy

$$
 T_P(C)=C+6\tau\mathbf1.
\tag{209.15}
$$

If $B_P(i,j)$ is the minimum cost of a whole six-edge Bob response from
$i$ to $j$, (209.15) implies

$$
 B_P(i,j)\ge6\tau+C_j-C_i\quad\text{for every }i,j.
\tag{209.16}
$$

These inequalities telescope along entire responding walks through
repeated periods, with their actual intermediate Bob vertices. There is
no period-boundary restart. Monotonicity and additive equivariance also
iterate (209.15) directly.

For every Bob start, the legal prefix $L$ from $A$, or $RL$ from $B$,
produces exactly $-\mathbf1$. Since $0\le C_i\le1$, this is at least
$C-2\mathbf1$. After $k$ periods its row is at least
$C+(6k\tau-2)\mathbf1$. An incomplete period has at most three $X$
edges, each with every entry at least $-1$ on this box, and nonnegative
$R$ edges. Its score is therefore at least $6k\tau-5$. At actual horizon
$n=m+6k+j$, where $m=1$ or $2$ and $0\le j\le5$, this is at least
$n\tau-5$ because $\tau\le0$. The horizons before the prefix have
score zero for the empty word or the initial $R$, and satisfy the same
bound. This proves the lower half of (209.3) for every start. The period
uses only X critical edges, so both $V$ and $V_X$ equal $\tau$.
The upper bound applies to the same infinite word's finite prefixes,
proving its attained rate at every physical horizon.

### 209.6. Actual seam density and the precise positive-strip overlap

At $a=0$ in Theorem 209.1, $0<r<t<1$ and $d=t-r<b<1$.
When $d$ is irrational, the ORIGINAL hypotheses of Theorem 208.3 hold.
Its actual four-edge critical macros from zero give dense diagonal rows
$(0,x,x)$, $0\le x\le1$. Theorem 209.3's seam has
$d=\sqrt2/4$, so it meets this irrationality condition. The optimized
rate is (209.2); the seam rotation's rate $-(r+b)/12$ is a lower witness,
not an alternative optimization formula. No density for $a<0$ is asserted.

For either seam theorem the VALUE formula covers every $0<a<d$.
Actual positive-strip density still requires ALL of (208.11):
$0<a<d$, $e=d-a\in(0,1-t)$, $0<b<1$, $b\ge e$, and irrational
$e/(1-t)$, together with $0<r<t<1$. The new optimized-value certificates
do not remove these hypotheses. At the fixed slice this restricts the
positive-strip density claim to
$3\sqrt2/4-1<a<\sqrt2/4$ with the stated irrational ratio.
The separate density theorem at $a=0$ uses its own rotation, not a
limit argument from this positive subinterval.

The following is the precise overlap of the broader theorem with Theorem 208.4. In addition to
(209.1), require

$$
 a\ge f(t,b),\qquad 2t-r-1<a<d=t-r,\qquad
 \frac{d-a}{1-t}\notin\mathbb Q.
\tag{209.17}
$$

The toll floor is included when it satisfies $a>2t-r-1$. Put $e=d-a$.
Then $0<e<q=1-t$, and $b\ge9/20>3/10\ge q>e$.
These are precisely the angular and positive-excess hypotheses of
Theorem 208.4. The actual rows reached from zero by its literal
four/six-edge critical macros have closure containing

$$
 (0,z,z-a),\qquad t\le z\le1.
\tag{209.18}
$$

For completeness, $Y_+R$ from zero gives phase $(0,a,0)$.
On $(0,z,z-a)$ the short macro $X_+RY_+R$ maps $z\mapsto z+e$
with gain $-(t+b)/3$ for $a\le z\le1-e$. The long macro
$X_-RX_+RY_+R$ maps $z\mapsto z+e-q$ with gain $(q-t-b)/3$
for $1-e\le z\le1$. At their common contact both words are physical,
with distinct outputs $z'=1$ and $z'=t$. After
$\lceil(t-a)/e\rceil$ short entry macros, choosing the short word below
$1-e$ and the long word otherwise implements irrational rotation by
$e/q$ in coordinate $(z-t)/q$. This supplies actual density from the
specified zero row, not density of virtual chart states.

The dense overlap has nonempty interior in the four real parameters,
with the irrational-ratio points dense in its open part. For every box
triple $(t,r,b)$, one has $f(t,b)\le11/180<d$ and $2t-r-1<d$,
so there are such $a$ arbitrarily close to $d$ from below. For irrational
$t$, $b>d$ throughout this box, and Proposition 208.6's reachability
transition at $a=d$ occurs while (209.2) stays constant on
$[f(t,b),\infty)$.

The ancestor's stronger constant floor $a\ge1/15$ automatically gave
$e\le q$ by its box estimate, and irrationality excluded equality.
The enlarged floor does not do that. For example

$$
 t=17/24,\quad r=7/20,\quad b=1/2,\quad a=f(t,b)=1/24
 \quad\Longrightarrow\quad e-q=1/40>0.
\tag{209.19}
$$

The value theorem includes this point, but Theorem 208.4 cannot certify
its density. Thus neither a positive excess alone nor membership in the
new value region is asserted to imply dense rows.

Density and exact value do coexist ON the closed toll floor. One exact
field fixture is

$$
 t=\sqrt2/2,\quad r=37/100,\quad b=23/50,\quad
 a=f_1(t,b)=\sqrt2/3-94/225>f_2(t,b).
\tag{209.20}
$$

All three box parameters are interior. Here

$$
 e=\sqrt2/6+43/900,\qquad
 0<e<q,\qquad
 \frac e q=\frac{193}{450}+\frac{343}{900}\sqrt2\notin\mathbb Q.
\tag{209.21}
$$

The exact inequalities follow by rational comparisons and squaring only
known positive quantities. The replay checks the actual entry word and
96 subsequent physical macros at this equality fixture. Irrational
rotation supplies the unbounded density claim; finite macro checks
supplement the displayed identities.

The published strict fixture (208.19),
$t=\sqrt2/2$, $r=\sqrt2/4$, $b=\sqrt2/3$, $a=1/8$, is also included.
Its previously supplied lower period is now optimal over ALL mixed
words, and

$$
 V=\frac19-\frac{\sqrt2}{12},\qquad
 \lambda=\frac{10-81\sqrt2}{1836},\qquad
 V-\lambda=\frac{97-36\sqrt2}{918}>0.
\tag{209.22}
$$

Here $\lambda$ is §208.4's rotation itinerary rate; $97^2>2\cdot36^2$
proves the strict sign. The new equality fixture uses a rational Y
angle, which is allowed by Theorem 208.4; the relevant irrationality is
$e/q$, not independent irrationality of both angles. No preparation
closure claim requiring two irrational angles is inferred from it.

### 209.7. Exact output, nonduplication, attribution and portable replay

At $K$ inputs, checking any of the three stated regions and returning
(209.2) uses only rational
field operations and ordered $K$ comparisons. For $p+q\sqrt2$, its sign
is decided by the signs of $p,q$ and, when they oppose, comparison of
$p^2$ and $2q^2$, retaining equality. Thus every supplied closed value
threshold terminates. There is no limiting search or row-state
enumeration in this output. This is compatible with §208.4's obstruction
to a finite deterministic evaluator of EVERY core word score; that
obstruction does not exclude an optimized-value formula.

The antecedent comparison was made at the common fixed SHA above.
Section 203 supplies the max-of-min column method; its explicit value
slice has different angles and both tolls below angle. Section 204's
X angle lies in $[41/100,21/50]$, disjoint from (209.1). Section 205
requires $r\ge2t-5/6$, whereas here $r\le3/8<2t-5/6$. Sections 206–207's
solved high-toll and both-above-angle regions exclude this below-angle X.
Section 208.2 already computes optimized horizons on the overlap
$a\ge d$, but asserts no formula (209.2); its finite core excludes
$a<d$. Section 208 explicitly records (209.4) at its field fixture as
a LOWER witness and declines an exact small-strip value formula.
Accordingly the all-mixed upper certificates, their four-parameter regions,
closed negative and affine floors and uniform physical bounds are the additions.
The period, dense-strip construction and column-potential method retain
their antecedent attribution.

The research author supplied the six-column certificate, period
calculation and $1/15$ ancestor proof. The extension author supplied
the affine floor, ten-column narrow seam box, eleven-column fixed slice,
static column data and exact replays. This publication audit independently
reconstructed the affine certificate, literal matrices, whole-Bob-path
period comparison and original/core horizon checks, integrated all three column lists
into the ancestor's physical proof, independently checked the new base
certificates and negative-excess horizons, and stated the necessary
seam and positive-strip density qualifications. It is an independent implementation and mathematical
audit after reading the supplied proofs, not a blind second discovery.
The original problem belongs to Tom Meyerovitch and Aidan Young. These
additions are repository-derived, with no exhaustive external priority
claim and no Lean/kernel or frozen acceptance asserted.

The portable bundle is intended for `replay/q61-209/` at publication.
It retains the [ancestor proof](../../../replay/q61-209/author/proof.txt),
[extension proof](../../../replay/q61-209/author/extension-proof.txt),
their unchanged replays under `author/`, the
[independent checker](../../../replay/q61-209/independent_check.py), and
[exact outputs and provenance](../../../replay/q61-209/provenance.json).
From that bundle, with Python 3 standard library and assertions enabled,
run

```sh
python3 -B author/replay.py
python3 -B author/verify_threshold.py
python3 -B independent_check.py
python3 -B seam_check.py
```

Both independent checkers import no supplied checker or discovery routine.
The compact seam checker verifies 960 rational path comparisons, 132
fixed-slice coordinate comparisons, both negative endpoints and four
physical seam contacts. It also checks literal horizons zero through five
under all twelve start conventions on thirteen fixtures, and 28,431
whole six-edge Bob paths. The new static JSON certificates retain their
author data; no exploration loop is committed.

The earlier independent checker imports no supplied checker. It reconstructs all
72 affine path slacks, their supporting-floor signs, 432 physical
period competitor comparisons, the preparation domination and column
bounds. Its exact literal game checks 12 fixtures, including eight box
corners at the closed floor, an interior switching-line contact, an
unbounded-toll example, the published field fixture and (209.20).
It checks all $3^7$ whole six-edge Bob paths per fixture (26,244 total),
original/core horizons zero through five under all 12 start conventions
(864 bounds), and the two actual dense macro itineraries. These finite
checks supplement the universal affine proof and induction, rather than
replace the all-word quantifier. Captured outputs and SHA-256 identities
are retained in the delivery bundle's manifest.

The unrestricted mixed-strip optimization problem outside this region,
a maximal no-mixing domain, arbitrary primitive-graph Q6.1 and Q6.2
remain unresolved. Neither undecidability nor a failure of $K$ membership
is proved. At preparation-free $a\ge d$ the preceding finite quotient
remains the applicable horizon algorithm; in the dense part the theorem
asserts the exact rate and uniform error bound, without a finite quotient
preserving every optimized horizon.

## 追加锚（本行以下为增补区）

## 210. Effective renewal optimization on the entire mixed quadrant

This append uses the immutable Theory revision
`c13819a851b589e65a6fff633c57f36d07c76b61`, including literal §§206–209.
It extends their sufficient finite-state and exact-value regions to the
whole mixed quadrant below. The finite object constructed here preserves
the optimized limiting value. Dense actual rows and the deterministic
all-word score obstructions of §208 remain compatible with this result.

The original game and question are due to Tom Meyerovitch and Aidan Young,
*Rationality and computability of the covering radius for sofic shifts*,
[arXiv:2603.21449v1, §4](https://arxiv.org/html/2603.21449v1#S4.E6) and
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1).
A fresh abstract and v1 HTML read on 11 December 2026 found only v1
(submitted 22 March 2026, 23:37:47 UTC). We use the displayed game formula:
Alice chooses her whole walk in $H$ before Bob chooses his whole response
in $G$. The adjacent prose's $H/H$ typo does not change that convention.

### 210.1. Statement, exact inputs and physical data

**Theorem 210.1 (Exact mixed-quadrant renewal algorithm).** Keep precisely
§208.1's eleven Alice edges, all nine Bob transitions, duration one for
every physical edge, preparation charge $10$, and loop cost $-1$. Write

$$
0<r<t<1,\qquad t\notin\mathbb Q,\qquad 0<b<1,\qquad
\theta_X=t,\quad r_X=r,\quad \theta_Y=b,\quad r_Y=b+a,\quad a\ge0.
$$

At represented inputs in $K=\mathbb Q(\sqrt2)$ with its positive real
embedding, a terminating exact algorithm computes the original value
$V\in K$, an eventually periodic actual Alice word attaining $V$, and
comparison with every closed threshold $z\in K$, including equality.
For each independently prescribed or free Alice/Bob start, with both
terminals free, $H_n=nV+O(1)$ at every physical horizon. The implicit
constant depends on the fixed input, uniformly over the finitely many
start conventions. The same limiting value holds in the six-edge core.

Let $p_X$ be the maximum cycle mean of the complete X-only pair graph
from the boundary seed $(0,0,1)$; one graph edge represents two physical
edges. For $0\le a<1$ set

$$
\begin{aligned}
N&=\left\lceil(1-a)/b\right\rceil,\quad s_k=\min(kb,1-a),\\
d_k&=\tfrac13-\max(1-b-s_k,a),\\
p_Y&=-b/3+\max\left(0,\max_{0\le k\le N}\frac{d_k}{k+1}\right),\\
p&=\max(p_X,p_Y),\quad c=p+b/3,\quad D=(1-b)/3-a-p.
\end{aligned}
\tag{210.1}
$$

If $c=0$ or $D\le0$, then $V=p/2$. Otherwise $c,D>0$ and the finite
graph in §210.3, with counter $0\le j\le J=\lfloor D/c\rfloor$, has
maximum cycle mean $q$ and

$$
V=\tfrac12\max(p,q),\qquad J\le N.
\tag{210.2}
$$

In particular the entire closed slab $1/3\le a<1$ has the direct value
$\frac12\max(p_X,-b/3)$. For $a\ge1$ the direct value is
$\frac12\max(p_X,1-a-b/3)$, agreeing at $a=1$. The general construction
optimizes mixed renewal cycles; it does not assume that a pure axis wins.
No algorithm for arbitrary primitive graph pairs is asserted.

For completeness the literal matrices are recalled here. In local indices
$(0,\mathrm{active},\mathrm{parked})$ put

$$
M_{u,v}(h)_{ij}=
\begin{pmatrix}0&\min(1,1-h)&1\\-\max(0,-h)&0&1\\0&-v&0\end{pmatrix}_{ij}
+(-h,2h,-h)_j/3,\qquad h\in\{u,u-1\}.
$$

For X use $(u,v)=(t,r)$; for Y use $(b,b+a)$ and exchange indices $1,2$
in both rows and columns, including the shifts. Retain

$$
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
$$

The four critical edges go $A\to B$, $R:B\to A$, and $L:A\to A$.
The other five $A\to B$ edges are the four matrices obtained by replacing
$-v$ by $1$ and subtracting $10$, and $U_I=R-10$. Alice's original/core
adjacencies are $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$
and $\left(\begin{smallmatrix}1&4\\1&0\end{smallmatrix}\right)$;
their squares and Bob's adjacency are positive.

Use the conditional row recursion
$T_e(S)_j=\min_i(S_i+M_e(i,j))$ and terminal score $\min_jT_w(S)_j$.
The initial row is zero for free Bob start, or one zero and two infinities
for a prescribed start. This is the minimum over whole responding walks,
by splitting at the last physical edge. It supplies Alice no Bob endpoint
observation. A return preserves the minimum and yields
$s\mathbf1+(0,x,y)$ with $0\le x,y\le1$; the loop gives
$(\min S-1)\mathbf1$. These are the literal identities of §206.1.

### 210.2. A monotone min-plus bias on the full square

**Lemma 210.2 (Whole-square X bias and Y estimates).** There is a
nondecreasing 1-Lipschitz function $h:[0,1]\to[0,1]$, $h(0)=0$, such
that for $\mathcal H(s\mathbf1+(0,x,y))=s+h(x)$ every X pair satisfies
$\Delta\mathcal H\le p_X$. For $0\le a<1$, every Y pair satisfies

$$
\Delta\mathcal H(Y_+)\le-b/3,\qquad
\Delta\mathcal H(Y_-)\le(1-b)/3-a.
\tag{210.3}
$$

Every $Y_-$ ends at the identical actual phase $C=(0,1,0)$, including
all closed guard contacts. The function $h$ is a proof object; the
algorithm does not compute its defining supremum.

Proof. On the X boundary $(0,x,1)$, §208.3's literal maps are

$$
\begin{aligned}
f_+(x)&=\min(x+t,1),&g_+(x)&=-t/3,\\
f_-(x)&=\max(0,\min(x,1-r)-(1-t)),&
g_-(x)&=(1-t)/3-((1-t)-x)_+.
\end{aligned}
$$

Lemma 208.1 makes the complete orbit of $x=0$ finite. With every vertex
a terminal, finite cycle deletion and an attaining cycle give
$B_k(0)=kp_X+O(1)$ for the best gain of $k$ pairs. Whole-row min-plus
nonexpansiveness gives $0\le B_k(x)-B_k(0)\le x$ for every real $x$.
Each $B_k$ is nondecreasing and 1-Lipschitz, because each whole-word
terminal minimum has these properties and a finite maximum preserves them.
Thus $\widetilde h(x)=\sup_{k\ge0}(B_k(x)-kp_X)$ is finite,
nondecreasing and 1-Lipschitz. Set $h=\widetilde h-\widetilde h(0)$.
Splitting at the first pair proves
$g_e(x)+h(f_e(x))\le p_X+h(x)$ for both signs, including $k=0$ in the
supremum. This does not presume that a supremum is attained.

At a general square input $(0,x,y)$, X-plus has the same gain $-t/3$
and an active output at most $f_+(x)$. For X-minus,
$u=\min(x,y-r)\le\min(x,1-r)$; its gain is at most $g_-(x)$ and its
active output is at most $f_-(x)$. These follow from (208.3), retaining
its normalization loss. Monotonicity of $h$ gives the claimed full-square
inequality for both signs, regardless of the parked coordinate.

In global coordinates $(x,y)$, (207.1) gives exactly

$$
\begin{aligned}
Y_+:\quad &x'=\max(x,a),\quad y'=\max(0,\min(y+b,x-a)),
&&g=-b/3-(a-x)_+,\\
Y_-:\quad &(x',y')=(1,0),
&&g=(1-b)/3+\min(y-(1-b),x-1-a).
\end{aligned}
$$

The Lipschitz estimates
$h(\max(x,a))-h(x)\le(a-x)_+$ and $h(1)-h(x)\le1-x$
prove (210.3), without discarding any tie. All are full conditional-row
identities, so no step restarts Bob. $\square$

From $C$, $k$ Y-pluses give $(0,1,s_k)$ with gain $-kb/3$; the next
Y-minus has gain $-b/3+d_k$ and returns to $C$. After $k=N$ the numerator
$d_k$ is constant. A positive quotient decreases as $k+1$ grows; a
nonpositive quotient is dominated by the pure-plus slope $-b/3$.
Bounded initial and terminal incomplete renewal pieces prove precisely
(210.1)'s pure-Y optimum, with actual periodic attainment. This recovers
the one-orientation formula of §207.3 rather than assuming a mixed formula.

Each critical matrix has diagonal sum zero, as does $R$. For a finite
initial row, the three constant Bob-vertex paths bound the score of every
critical word by the average initial coordinate, independently of length.
Consequently all attained pair slopes and every actual graph cycle mean
are nonpositive. Also $p_X\ge-t/3>-1/3$ and $p_Y\ge-b/3$, by pure
plus words. Thus $-1/3<p\le0$ and $c\ge0$. These diagonal paths give
the needed cap even when a large toll makes another assignment cheaper.

### 210.3. All renewal lengths and the complete finite optimizer

If $a<1/3$ then $d_N=1/3-a>0$, hence $p_Y>-b/3$. Therefore $c=0$
forces $a\ge1/3$ and $D=1/3-a\le0$. If $c=0$ or $D\le0$, the bias
bounds every pair by $p$ and a pure attaining word gives $V=p/2$ in the
pair core. In particular at $a=1/3$, all $d_k\le0$, $p_Y=-b/3$ and
$D=-c\le0$. This explicitly includes the equality contact.

Suppose now $c,D>0$. Between two consecutive Y-minuses consider a complete
renewal starting at $C$, containing any number of X pairs and $j$ Y-pluses,
and ending with the next Y-minus. Let its pair length be $m$ and scalar
gain $G$. Summing Lemma 210.2 and using identical initial/final phases gives

$$
G-mp\le D-jc.
\tag{210.4}
$$

This holds for every length and every X subword. Thus $j>J=\lfloor D/c\rfloor$
strictly loses to the already attainable $p$. Since
$D=(1/3-a)-c>0$, necessarily $a<1/3$. At saturation (210.1) gives
$c\ge(1/3-a)/(N+1)$, so $D/c\le N$ and $J\le N$, with equality retained.
The floor and ceiling use exact field comparison, with no numerical
near-equality decision.

Start with $S_0$, the complete X-only closure of $C$. For $0\le j<J$,
let $S_{j+1}$ be the complete X-only closure of $Y_+(S_j)$. Lemma 208.1
applies to every fixed square seed and every finite seed list, so each
closure is finite; exact forward expansion at field inputs terminates.
There is no cutoff on X length and no uniform bound on closure size is
claimed. Keep separate copies of equal rows at different counter levels.

The graph has vertices $(j,S)$ for $S\in S_j$, both X-pair successors
at the same level, Y-plus to level $j+1$ when $j<J$, and Y-minus from
EVERY vertex to $(0,C)$. Every edge retains its native scalar gain and
has pair duration one, hence physical duration two. Every vertex is
actually reachable from $(0,C)$. Let $q$ be the maximum cycle mean and
$\lambda=\max(p,q)$.

A complete renewal with $j\le J$ is a closed graph walk through $(0,C)$,
so its gain is at most $qm$. With $j>J$, (210.4) gives at most $pm$.
For an arbitrary word, the initial piece before the first Y-minus and
the terminal piece after the last have no Y-minus. Their centered
$\mathcal H$ increments are nonpositive, except the first Y-minus adds
at most $D$. Complete middle renewals have the preceding bound, with
no constant charged per renewal. Since $0\le h\le1$, every length-$k$
pair word from any square input has scalar gain at most
$\lambda k+D+2$. A word with no Y-minus has gain at most $pk+1$.
This proves the upper bound for arbitrarily many retained or discarded
renewals, including arbitrary initial/terminal fragments.

Conversely $p$ has a pure attaining period or the pure-plus word. A maximum
mean graph cycle is an actual finite Alice pair word and takes its actual
row to itself plus its cycle gain. Reach it from $C$ by a finite graph
path; one Y-minus reaches $C$ from any square row. Repetition attains $q$.
For a pure-X boundary cycle, comparison of its finite eigenrow with the
row after $L$ also transfers its rate: the score difference for every
common suffix is bounded by their sup-norm distance. Thus $\lambda$ is
exactly the whole pair-core optimum, with an ordinary eventual period.
Finite field operations, comparisons and enumeration of simple cycles
compute the maximum mean and a cycle. All vertices are legal terminals;
partial final periods have bounded cost. This proves (210.2) and exact
closed threshold decisions at field inputs.

One may instead use the simpler explicit cap period for $0\le a<1/3$:
put $\epsilon=1/3-a$, $y_{\rm cap}=-b/3+\epsilon/(N+1)$,
$p=\max(p_X,y_{\rm cap})$, and keep only levels $0,\ldots,N-1$.
Indeed (210.4) becomes $G-mp\le\epsilon-(j+1)c\le0$ for $j\ge N$.
A discarded equality is already attained by the base cap period.
Maximizing this graph's mean with $p$ gives the same whole value. The
sharper algorithm above retains $J=\lfloor D/c\rfloor$ and its ties.

For $a\ge1$, both Y signs reset $C$ with gains
$x-a-b/3$ and $x-a-b/3-2/3$. The same bias bounds their increments by
$1-a-b/3$ and that quantity minus $2/3$. Y-plus repeated at $C$ attains
the first bound. This proves the high-slab formula, including $a=1$;
the applicable finite quotient antecedent is Theorem 208.2.

### 210.4. Original edges, starts, physical clock and terminals

Lemma 206.1 replaces every preparation-return pair by $LL$ entrywise at
the same duration and endpoints; an unmatched final preparation is
replaced by $L$ at the same duration, using the free Alice terminal.
The original charge $10$ exceeds its sufficient fee. Entrywise order
propagates through every prefix and suffix, including singular starts.
Therefore all eleven-edge optimized horizons equal their core counterparts.
Individual preparation-word scores are not identified by this replacement.

For the loop, Lemma 206.2 applies to these exact matrices and gives
$V=\max(\lambda/2,-1)$ and $H_n=nV+O(1)$. Since
$\lambda\ge p_X\ge-t/3>-1/3$, this is $V=\lambda/2$.
Alternatively every X-minus pair entry is at least
$-2(1-t)/3-r>-1$, so replacing loops by these pairs is a strict full-row
improvement with one extra physical edge per loop; the independently
proved $\lambda\le0$ has the correct sign for that upper bound.

From Alice $B$ retain the forced initial $R$. From Alice $A$ with a
singular Bob start, process the literal first pair or $L$ to obtain one
of finitely many finite square seeds. For the lower word use $L$ or $RL$
to obtain a common finite constant row from every Bob start; bounded
row comparison transfers a pure period, or a Y-minus and graph path
reach a mixed cycle. A final unmatched critical edge has exactly the
same minimum after its hypothetical return, because $R$ preserves it.
This costs one bounded physical-time correction. Every partial period
has bounded length and cost. These arguments handle every physical
horizon, every independently prescribed/free start, and free Bob and
Alice terminals. No graph-boundary reset of Bob or online feedback
interpretation is involved. This completes Theorem 210.1. $\square$

### 210.5. Dense fixtures beyond every region of §209

**Proposition 210.3 (Exact optimized values on dense actual cores).** Put
$\theta=\sqrt2-1$, $t=\theta$, $r=3\theta/4$, $b=\theta/4$. At $a=0$
and at $a=\theta/100$, respectively, the whole eleven-edge optimized
physical values are

$$
V_0=(7-5\sqrt2)/120,\qquad V_1=(353-253\sqrt2)/6000.
\tag{210.5}
$$

Both are attained by the actual 20-edge period $(Y_+R)^9Y_-R$ after a
finite prefix, with $H_n=nV_i+O(1)$ for every start convention above.
Nevertheless neither core has a finite deterministic additive automaton
preserving every legal word score.

Proof. At $a=0$, $d=t-r=b$ is irrational, including the CLOSED angular
contact $b=d$ in Theorem 208.3, whose dense diagonal and residual suffix
obstruction apply. At positive $a$, $e=d-a=6\theta/25$ lies in $(0,1-t)$,
$b>e$, and $e/(1-t)=3\sqrt2/25$ is irrational. Theorem 208.4 supplies
the dense segment and its exact residual obstruction. Here $t<7/10$,
so these fixtures are outside every value region of §209.

The exact replays exhaust the pure-Y candidates of (210.1), with the
winner $k=9$. Their pair slopes are $p_0=(7-5\sqrt2)/60$ and
$p_1=(353-253\sqrt2)/3000$. Both strictly exceed
$p_{\rm old}=(7-5\sqrt2)/15$, the smaller-toll X value from §199.
The author's monotone toll comparison bounds the actual $p_X$ by
$p_{\rm old}$; the independent replay also verifies that upper bound
on the complete ACTUAL X-boundary graph, without presuming equality.
Thus $p=p_i$. In each case $D=9c>0$, so $J=9$ exactly.

Complete X-only expansion gives layer sizes
$13,27,37,50,63,77,90,104,117,129$ on the seam and
$13,32,53,80,111,149,196,250,308,384$ on the positive strip.
The graphs have respectively 707 vertices/2699 arcs and
1576 vertices/5920 arcs. Exact feasible potentials satisfy
$g(u,v)+h_u-h_v\le p_i$ on EVERY arc. The actual full physical period
maps $(0,1,0)$ to itself plus $10p_i$, with all nine endpoint
inequalities against whole Bob competitors. Hence the graph bound is
equal to the attained lower rate, and the analytic renewal estimate
bounds every omitted length. This proves (210.5). $\square$

The value certificate in this proposition permits optimization on dense
cores. The obstruction concerns a single finite deterministic machine
preserving EVERY normalized continuation score, including the empty
suffix. It does not obstruct this finite optimizer, nondeterministic
representations, exact field membership or finite-horizon enumeration.

A further consequence of Lemma 210.2 is limited to no-reset itineraries:
if $0\le a<1/3$ and such an itinerary has positive limiting Y-plus
frequency $f$, its pair rate is at most
$(1-f)p_X-fb/3$, strictly below the attainable
$\max(p_X,y_{\rm cap})$. This applies to the canonical dense rotations
of Theorems 208.3–208.4 when their stated hypotheses hold in this range.
It is not a general mixed no-mixing theorem or a claim about itineraries
with Y-minus resets.

### 210.6. Provenance, exact audit and pending formalization

The supplied research author owns the renewal construction in
`author/renewal-theorem.txt`, its refinement, and exact replay. The
root review supplied the explicit $J\le N$ observation and diagonal-path
cap clarification in `author/root-audit.txt`. This publication contributes
a separate serial mathematical audit, full-square bias verification,
all-length and physical-transfer proof organization, and a standalone
physical-matrix replay importing neither the author checker nor discovery
code. The author's two outputs were rerun byte for byte. The independent
checker constructs every graph successor from literal min-plus matrices,
checks the actual X upper graph, all arc potentials, the nine whole-period
endpoint inequalities, all five preparation dominations, singular/free
first rows, and closed $a=1/3,1$ contacts. Finite checks supplement the
universal proof; sampled length searches are not a premise.

The stable exact proof and certificate bundle is
[replay/q61-renewal](../../../replay/q61-renewal/). Run
`python3 -B author/replay.py seam`, `python3 -B author/replay.py positive`,
and `python3 -B independent/check.py` from that directory. Its provenance
manifest pins source blobs and artifact digests. Existing §§206–209 own
the literal data, same-horizon preparation and loop transfer, finite
single-X closures, prior value regions and dense residual obstructions.
The new contribution is the whole mixed-quadrant optimizer cutoff,
its contact bounds and the dense optimized fixtures beyond §209.
This is a repository-derived result; no claim of exhaustive literature
priority is made. Author artifacts and this contribution are under the
repository's Apache-2.0 license; the arXiv paper retains its own license.

The precise formalization extension belongs in the existing
[Requests #1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930):
Lemma 210.2's monotone full-row bias, Theorem 210.1's all-length finite
renewal construction and physical transfer, and Proposition 210.3's
exact dense certificates. Native ingestion leaves these as outstanding;
no Lean/kernel proof or frozen acceptance is claimed. General primitive
Q6.1, Q6.2 and a general no-mixing theorem remain unresolved here.

## 追加锚（本行以下为增补区）

## 211. Finite-alphabet renewal values, threshold decisions and an exact exceptional strip

This append uses Theory revision `c58b4e7f2309c548b0870ce137c317445159fcba`, including §§207–210. It extends the supplied `finite-y-alphabet-extension.txt` and preserves Theorem 207.4's all-above-angle finite quotient. The new claims concern the particular physical family below. Meyerovitch and Young's [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) asks whether an algorithm outputs an exact value in finite time for arbitrary primitive graphs with payoffs in $K=\mathbb Q(\sqrt2)$, and separately whether that value belongs to $K$. Their [displayed game in §4](https://arxiv.org/html/2603.21449v1#S4.E6) maximizes over Alice's whole walk in $H$, then minimizes over Bob's whole responding walk in $G$. The adjacent prose's $H/H$ typo does not alter that formula. Field membership, lower-threshold decision and real approximation below do not supply uniform exact field output in the unresolved tie.

### 211.1. Physical family and the common renewal bound

Keep §208.1's literal matrices, three Bob vertices, all nine Bob transitions, return $R$, loop $L_{ij}=-1$, preparation fee $10$, and duration one for every physical edge. There is one X label $(t,r)$ with $0<r<t<1$ and irrational $t$, and a nonempty finite set of Y labels $(b_i,b_i+a_i)$, $1\le i\le s$, with $0<b_i<1$ and $0\le a_i<1$. Every Y label exchanges the same two indices relative to X, in both rows and columns including shifts. Retain both signs for every label, one charged preparation per critical edge, and $U_I=R-10$. Thus there are $2s+2$ critical edges, $2s+3$ preparations, $R$ and $L$: $4s+7$ original letters and $2s+4$ core letters. Alice's full/core adjacencies are

$$
\begin{pmatrix}1&4s+5\\1&0\end{pmatrix},\qquad
\begin{pmatrix}1&2s+2\\1&0\end{pmatrix};
$$

their squares are positive. All starts are independently prescribed or free, and both terminals are free. At field inputs the positive real embedding of $K$ is specified.

Write $p_X$ for the finite X boundary graph's exact pair rate and $p_i$ for (210.1)'s pure-Y rate with parameters $(b_i,a_i)$. Set

$$
\begin{aligned}
p&=\max(p_X,p_1,\ldots,p_s),&c_X&=p-p_X,&c_i&=p+b_i/3,\\
D_i&=(1-b_i)/3-a_i-p,&D&=\max_iD_i,&D_+&=\max(D,0).
\end{aligned}
\tag{211.1}
$$

Each $c$ is nonnegative and $p$ has an actual pure periodic attaining tail. Call a critical edge followed by $R$ a pair. Let $C=(0,1,0)$ be the normalized row after any Y-minus pair. A complete renewal starts at $C$, has only X pairs and Y-plus pairs before its final Y-minus, and has pair length $m$ and native scalar gain $G$.

**Lemma 211.1 (Full-alphabet renewal inequality).** For every such renewal ending in $Y_i^-$,

$$
G-mp\le D_i-n_Xc_X-\sum_j n_jc_j\le D,
\tag{211.2}
$$

where $n_X$ and $n_j$ count its nonreset X and $Y_j^+$ pairs. A no-reset word of $k$ pairs from any square row has scalar gain at most $kp+1$.

Proof. Lemma 210.2's single monotone bias $\mathcal H(s\mathbf1+(0,x,y))=s+\mathfrak h(x)$ applies to every Y label: X increments are at most $p_X$, Y-plus increments at most $-b_i/3$, and Y-minus increments at most $(1-b_i)/3-a_i$. Its oscillation is at most one. Sum these inequalities; the bias cancels at the two identical conditional rows of a renewal. For no-reset words retain the one bounded endpoint difference. These are whole-row identities; a renewal boundary does not restart Bob. $\square$

### 211.2. Membership, computable lower predicates and the exact-output regions

**Theorem 211.2 (Finite-alphabet value and effective conclusions).** Let $\lambda$ denote the optimized pair rate. Then

$$
\lambda=\max\left(p,\sup_{\text{complete renewals }w}\frac{G(w)}{|w|}\right),
\qquad -1/3<\lambda\le0,\qquad V=\lambda/2.
\tag{211.3}
$$

For every field input, $V\in K$, an eventually periodic physical Alice word attains $V$, and every original/core horizon satisfies $H_n=nV+O(1)$ for all the stated starts and free terminals. The following distinctions hold.

1. For every supplied $z\in K$, the closed lower predicate $V\ge z$ terminates, including equality. Consequently rational interval approximations to $V$ of arbitrarily prescribed positive rational width are computable.
2. Exact coefficients in $K$, an attaining tail and full field comparison are computable in each standard finite case: all $c_i>0$; $c_X>0$; zero-price Y-plus labels exist and their least $a_i$ is at least $d=t-r$; or $D\le0$. They are also computable whenever a strict physical renewal incumbent $\eta>p$ is supplied or found.
3. In the remaining simultaneous tie $`p_X=p=-b_*/3`$, let $`a_*`$ be the least toll excess among zero-price Y-plus labels. If $D>0$ and $`a_*\le1/3+b_*`$, an explicit strict incumbent exists, so exact field output terminates there too. Uniform exact field representation in the remaining arbitrary tie is open here.

Proof. Split any word at its Y-minus pairs. Initial and terminal incomplete pieces have no reset, except possibly the first final reset, and contribute only a bounded correction to the rate in (211.3); one may use $D_++2$ for square inputs. Complete middle renewals have no constant charged per renewal. Pure periods and repetitions of actual complete renewals give the matching lower bound. Constant Bob-vertex paths, averaged over the three vertices, bound every critical pair rate by zero because each critical matrix and $R$ have diagonal sum zero. Also $p\ge p_X\ge-t/3>-1/3$.

If $\lambda=p$, a pure attaining tail suffices. If $\lambda>p$, the supremum in (211.3) supplies some finite renewal rate $\eta>p$. Put

$$
M_\eta=\left\lfloor\frac{D_+}{\eta-p}\right\rfloor.
\tag{211.4}
$$

Every longer renewal has mean at most $p+D_+/m<\eta$. There are finitely many words of length at most $M_\eta$, and their native matrix products have gains in $K$. Their maximum mean attains $\lambda$ and belongs to $K$. This proves membership and periodic attainment without claiming that the equality branch is effectively recognizable. Given an incumbent, (211.4) is a terminating exact algorithm. It changes no edge gain or duration.

For the lower predicate put $h=2z$. If $h\le p$, answer yes. If $h>p$ and $D\le0$, answer no. Otherwise enumerate literal complete renewals of pair length at most

$$
M_h=\left\lfloor\frac{D}{h-p}\right\rfloor.
\tag{211.5}
$$

Answer yes precisely when one has $G\ge mh$. Equality at the floor is retained. If none does, the finitely many retained means are strictly below $h$, and every longer renewal has mean at most $p+D/(M_h+1)<h$. Together with $p<h$ these give a uniform strict upper bound, so the answer is no even when a supremum is considered. Equivalently, a candidate ending in $Y_i^-$ must satisfy the stronger positive weighted budget

$$
n_X(h-p_X)+\sum_j n_j(h+b_j/3)\le D_i-(h-p).
\tag{211.6}
$$

All quantities in this finite test admit exact field comparison. Bisection of the rational physical interval $[\lfloor p/2\rfloor,0]$, using this predicate, gives the stated real approximations. Approximation and membership alone do not produce a terminating exact coefficient-output procedure.

For the standard finite cases, count positive-price nonreset letters and use $J=\lfloor D/c\rfloor$ when $D>0$, with $c$ the least counted positive price. In the first case leave X uncounted and use Lemma 208.1 for each finite seed list. In the second case count X: the uncounted Y-plus labels all have $b_i=-3p$ and $a_i\ge1/3$. Their least excess dominates the others entrywise on the native matrices, and its iterates reach the cap after finitely many steps. In the third case this same elimination leaves X and one Y-plus with $a_i\ge d$, whose closure from every finite seed set is finite by Theorem 208.2. Successively close each counter level under the uncounted letters and retain every Y-minus return to $(0,C)$. Inequality (211.2) bounds every omitted renewal by $p$; the graph's maximum mean and $p$ give the exact value. If $D\le0$, (211.2) directly gives $\lambda=p$.

For the new tie case, $`a_*\ge1/3`$ by (210.1). From $C$, $`N=\lceil(1-a_*)/b_*\rceil`$ repetitions of the least-excess free plus reach $`(0,1,1-a_*)`$ with gain $Np$. Following them by $Y_i^-$ gives centered renewal excess

$$
\gamma_i-p=\min\left(D_i,\frac{1+2b_i+b_*}{3}-a_*\right),\qquad
\gamma_i=(1-b_i)/3-\max(a_*-b_i,a_i).
\tag{211.7}
$$

Choose $D_i>0$. Necessarily $`b_i>b_*`$: all $`b_i\ge b_*`$, while equality would make $c_i=0$, $a_i\ge1/3$ and $D_i\le0$. Hence at the closed boundary $`a_*\le1/3+b_*`$ the second argument in (211.7) is at least $`2(b_i-b_*)/3>0`$. The actual renewal rate $\eta=(Np+\gamma_i)/(N+1)$ exceeds $p$ and triggers (211.4). Enumerating renewals semidecides strict excess in every other case; termination when no strict excess exists has not been proved.

Finally Lemmas 206.1–206.2 transfer these pair statements to the literal original game. Each charged preparation-return is dominated entrywise by $LL$, and a last unmatched preparation by $L$, at the same duration; fee $10$ works label by label. This equates optimized horizons, not each discarded word's score. The loop reduction gives $V=\max(\lambda/2,-1)=\lambda/2$. From Alice $B$ take its forced initial $R$; from singular Bob starts process the literal first pair or $L$. The entries $L$ or $RL$ give a common finite constant row for the lower tail, and bounded row comparison transfers a pure eigenperiod or one Y-minus reaches $C$ for a renewal period. A final unmatched critical edge has the same minimum after its hypothetical return. Free terminals permit every partial final period. These bounded initial, odd-horizon and final corrections establish $H_n=nV+O(1)$ at every physical horizon, uniformly over the finitely many start conventions. $\square$

### 211.3. The original two-Y fixture and its exact exceptional strip

**Proposition 211.3 (A 17-pair optimizer throughout the exceptional strip).** Take

$$
t=\frac{\sqrt2}{2},\quad r=\frac1{10},\quad
p_X=p=\frac{65\sqrt2-93}{510},\quad b_*=-3p,
\quad b_1=\frac9{10},\quad a_1=0.
\tag{211.8}
$$

For every real $`1/3\le a_*<d=t-r`$ the resulting 15-letter original game, with two Y labels on the same orientation, satisfies

$$
V=\frac{1040\sqrt2-1471}{17340},\qquad
P=(Y_*^+R)^{16}Y_1^-R,\qquad |P|=34.
\tag{211.9}
$$

After a finite entry, the actual tail $P^\infty$ attains this value from every prescribed/free start, with the horizon conclusion of Theorem 211.2.

Proof. At $`a_*=1/3`$, the complete native X boundary graph has 19 vertices and 38 arcs. An exact feasible potential bounds its mean by the displayed $p$; the 17-pair X word with signs $+--+--+---+--+---$ returns $(0,0,1)$ to itself with gain $17p$. Formula (210.1) gives $`p_*=-b_*/3=p`$ and $p_1=-1/15<p$. The fixture is therefore in the simultaneous tie with $D>0$. Exact comparison gives

$$
15b_*<1/10<16b_*<1-d,
\qquad \eta:=\frac{16p+1/30}{17}=\frac{1040\sqrt2-1471}{8670}>p.
\tag{211.10}
$$

From $C$, the sixteen free pluses give $`(0,1,16b_*)`$ with gain $16p$; $Y_1^-$ then gains $1/30$ and returns $C$. Moreover $D=1/30-p=17(\eta-p)$, so (211.4) retains exactly lengths at most 17. Renewals ending in $`Y_*^-`$ have $`D_*=0`$ and cannot beat $p$; a renewal containing $Y_1^+$ loses to $p$ because $c_1=p+3/10>D$. It remains to retain $`X_+,X_-,Y_*^+`$ through nonreset level 16 and $Y_1^-$ back to $C$.

The exact physical-matrix replay constructs all these levels, with sizes

$$
1,3,8,15,25,37,54,75,99,130,165,208,263,325,397,485,583.
$$

For a normalized row $S$ at level $j$, let $F_j(S)$ be the largest native prefix gain, starting with $F_0(C)=0$. Taking actual matrix successors defines $F_{j+1}(S')=\max(F_j(S)+g_e(S))$. The replay verifies $F_j(S)+g_{Y_1^-}(S)\le(j+1)\eta$ at every state. Thus $\phi(j,S)=F_j(S)-j\eta$ satisfies $g_e+\phi(u)-\phi(v)\le\eta$ on all 9,743 arcs of this 2,873-vertex graph, with equality on the attaining cycle. The full physical product additionally satisfies $T_P(C)=C+17\eta\mathbf1$, including all nine Bob endpoint inequalities. These finite certificates and the analytic cutoff prove the universal upper and lower bounds.

Increasing $`a_*`$ decreases the native Y-star matrices entrywise, so the optimum cannot increase. The same attaining word and row identity persist whenever $`a_*\le1-16b_*`$. Since $`d<1-16b_*`$, this proves the whole stated strip, including represented field inputs. There are six critical edges, seven preparations, $R$ and $L$, and the replay checks every preparation domination and singular/free initial row. $\square$

### 211.4. Dense physical word scores in the same tied game

**Proposition 211.4 (Dense free base without an optimizer obstruction).** At (211.8) with $`a_*=1/3`$, the core has infinitely many normalized continuation-score residuals. No single finite deterministic additive automaton preserves every core word score, although Proposition 211.3 gives a finite exact value optimizer.

Proof. Set $a=1/3$, $q=1-t$, $e=d-a$, $`U=Y_*^+R`$, $Q_\pm=X_\pm R$, and $Z=U^{44}$, of physical duration 88. Exact comparison gives

$$
0<e<q,\qquad e\le44b_*<1,\qquad
\frac eq=\frac2{15}+\frac{17\sqrt2}{30}\notin\mathbb Q.
\tag{211.11}
$$

Write $L_a(z)=(0,z,z-a)$. From $C$, the actual word $Q_-Q_+Z$ reaches $L_a(t)$. Literal pair formulas show that $Q_+Z$ for $z<1-e$, and $Q_-Q_+Z$ for $z\ge1-e$, implement

$$
z\longmapsto\begin{cases}z+e,&z<1-e,\\z+e-q,&z\ge1-e,\end{cases}
\qquad t\le z<1.
\tag{211.12}
$$

The two macro durations are 90 and 92 physical edges; their native gains are $-t/3+44p$ and $q/3-t/3+44p$. The equality branch maps $z=1-e$ exactly to $t$. Thus actual finite prefixes reach a dense subset of this irrational rotation interval. On its nonempty subinterval $t<z<1-e$, the actual suffix $Q_-$ has normalized score $z-a-r-2q/3$, strictly varying with $z$. Prefixes reaching these rows therefore have infinitely many distinct residual functions, including the empty suffix convention of §208.2. A finite deterministic additive machine, even with state final outputs and potentials, permits only finitely many such residuals. This is a word-score obstruction; it does not contradict optimized-value computation, a nondeterministic min-plus evaluator, or Theorem 211.2. $\square$

### 211.5. Attribution, exact checks and remaining scope

Meyerovitch and Young own the original game and questions. Theorem 207.4 and its supplied finite-alphabet proof retain the all-above-angle quotient; §§206–208 retain the native row maps, preparation/loop/start transfer, single-X closures and residual criterion. The supplied §210 author and root audit retain their monotone bias, single-Y renewal construction, cutoff refinements and dense-value fixtures. The author of the [finite-Y extension](../../../replay/q61-y-alphabet/author/finite-y-alphabet-extension.txt) supplies the multi-Y standard cases and newly appended membership, threshold, approximation and $`a_*\le1/3+b_*`$ arguments. The preserved [exceptional-tie audit](../../../replay/q61-y-alphabet/author/exceptional-tie-audit.txt) supplies the exact 17-pair strip and dense physical word obstruction. This appendix integrates those contributions and spells out the uniform tail-gap and physical alphabet-count checks; no prior author output is relabelled as new work.

The companion [replay.py](../../../replay/q61-y-alphabet/replay.py) is the recovered standalone item-29 physical-matrix replay, with exact integer bracketing and added budget/general-alphabet checks. It imports no supplied author checker. The separate [independent_check.py](../../../replay/q61-y-alphabet/independent_check.py) constructs the physical matrices independently and recomputes the X mean by Karp's formula, then checks the period, strip, starts and rotation contacts. Run both with `python3 -B` and assertions enabled. A separate reviewer received the supplied sources and draft, approved the proofs, and authored that independent checker. Finite checks supplement the proofs; none is used to extrapolate an all-length assertion. The arXiv v1 Q6.1 statement and whole-walk formula were read directly for this audit. The supplied finite-Y note has SHA-256 `ed9fd92506ab5b2e21f5a7a044e43a4f5d9c51ad5892db09dafdccb8c9bb7ae1`. The [provenance bundle](../../../replay/q61-y-alphabet/provenance.json) pins the author inputs, exact replay sources and captured results. The checked draft was prepared with Theory input read-only; this append preserves all earlier manuscript and ledger identities.

These are repo-derived ordinary mathematical results, without an exhaustive external priority claim. Uniform exact field representation for the residual arbitrary tie, a finite deterministic evaluator for every original word, unrestricted primitive-graph Q6.1 and Q6.2, and a universal mixed no-mixing theorem are not proved here. No Lean/kernel verification or frozen acceptance is claimed; native ingestion leaves the formalizable statements outstanding.

## 追加锚（本行以下为增补区）

## 212. Exact finite-alphabet output by useful-plus deletion

This append uses immutable Theory pin `2d094fc83ee81b573a4d462a0dea28b780aa6316`, including §§208–211. It closes §211.2's remaining simultaneous tie for that physical family. The earlier bytes and their historical statements of scope remain unchanged. The original game and both quantifiers of [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) belong to Tom Meyerovitch and Aidan Young. Their displayed §4 formula maximizes over Alice's whole walk in H before minimizing over Bob's whole responding walk in G, with free terminals. A fresh abstract and v1 HTML read on 11 December 2026 found only v1, submitted 22 March 2026. The adjacent prose's H/H typo is resolved by that displayed formula.

### 212.1. Exact-output statement and the length comparison

**Theorem 212.1 (Terminating exact output on the entire §211 family).** Keep exactly §211.1's physical data: one X label with $0<r<t<1$ and irrational t, a nonempty finite set of same-orientation Y labels $(b_i,b_i+a_i)$ with $0<b_i<1$, $0\le a_i<1$, both signs, their charged preparations and $U_I$, return R and loop L. All nine Bob transitions remain, every physical edge has duration one, and the preparation charge is ten. For represented inputs in $K=\mathbb Q(\sqrt2)$ in its positive real embedding, an algorithm terminates with the exact two rational coefficients of $V\in K$, an actual eventually periodic attaining Alice word, and comparison with any supplied field threshold, including equality. Every independently prescribed/free pair of starts, with both terminals free, satisfies $H_n=nV+O(1)$ at every physical horizon. The original/core Alice alphabets have $4s+7$ and $2s+4$ letters.

Use $p,p_X,c_i,D_i,D$ from (211.1). The standard cases of Theorem 211.2 already supply this result except when

$$
p_X=p=-b/3,\qquad b=b_*>0.
\tag{212.1}
$$

Among zero-price Y-plus labels choose the least excess $a=a_*$. They all have angle b. Larger excess decreases the literal native matrices entrywise, so replacing such a plus by the chosen plus U improves the full conditional row at the same duration. Here U denotes its critical-return pair. This replacement concerns optimization; it need not preserve the discarded word's score.

**Lemma 212.2 (Centered componentwise deletion, including equality).** At a square row $S=s\mathbf1+(0,x,y)$, the exact native map satisfies

$$
T_U(S)-p\mathbf1=
\begin{cases}
s\mathbf1+(0,x,\min(y+b,x-a)),&x\ge a,\\
s\mathbf1+(x-a,x,x-a),&x<a.
\end{cases}
\tag{212.2}
$$

Retain U precisely when $x>a$ and $y<x-a$. Otherwise its centered output is componentwise at most S, including both contacts $x=a$ and $y=x-a$. Scan a complete renewal from C, testing this guard at the current retained row and skipping every unhelpful U. If the original and retained pair lengths and scalar gains are $(m,G)$ and $(m',G')$, then

$$
m'=m-k\ge1,\qquad G-mp\le G'-m'p,
\tag{212.3}
$$

where k is the number of deleted pairs. Counted letters and the final Y-minus remain.

Proof. Equation (212.2) is the full-row identity of Lemma 210.2 with its scalar normalization retained. A retained U has gain p, keeps x fixed and strictly increases y. Each map $S\mapsto T_e(S)-p\mathbf1$ preserves componentwise order and commutes with common scalar additions. Induct over the original word. Applying a kept letter preserves domination; at a skipped U, (212.2) at the retained row puts its unchanged row above the original successor. The induction uses the current retained row, even after previous deletions changed it. Both final Y-minus maps have normalized output C, so terminal domination is exactly (212.3).

Write $E=G-mp$, $E'=G'-m'p$. If $G/m>p$, then $E'\ge E>0$ and $m'\le m$, hence $G'/m'=p+E'/m'\ge G/m$. More generally, if every retained renewal has mean at most $\lambda\ge p$, then

$$
G\le mp+m'(\lambda-p)\le m\lambda.
\tag{212.4}
$$

This proves the necessary length comparison even when $\lambda=p$ or $E\le0$. If an original renewal meets a closed threshold $h\ge p$, its retained version does too, since $G'\ge G-kp\ge m'h+k(h-p)$. No Bob endpoint has been observed or restarted. $\square$

### 212.2. Complete finite useful-plus closure

**Lemma 212.3 (Finite useful closure from every finite seed list).** Fix $0<r<t<1$ with irrational t, $0<b<1$, $0\le a<1$, and any finite set of square seeds. Under the two native X pairs and U restricted to $x>a$, $y<x-a$, only finitely many normalized rows are reachable. Exact forward expansion at field inputs terminates. This lemma requires no further relation among a, b, $d=t-r$ and $p_X$.

Proof. Put $q=1-t$, $d=t-r$, $u=\min(x,y-r)$. The literal pair maps are

$$
\begin{aligned}
X_+:&\quad x'=\min(x+t,1,y+d),\quad y'=y,\quad g=-t/3,\\
X_-:&\quad x'=\max(u-q,0),\quad y'=\min(1,y+(q-u)_+),\quad
g=q/3-(q-u)_+.
\end{aligned}
\tag{212.5}
$$

All retained maps make y nondecreasing. Use §208.1's closed uncut X guards: $x\le y-r$, and $x\le q$ for plus or $x\ge q$ for minus. An uncut step keeps y and translates x by t or $t-1$. Its input lies in $[0,1-r]$. The inverse translates of the open forbidden arc $(1-r,1)$ cover the circle by irrationality; a finite subcover bounds every uncut run by some H. Physical zero and one stay distinct. In particular a physical phase one cannot be an uncut input, so using the circle for this bound loses no endpoint case.

After a strict X cut the active coordinate, expressed using the NEW y, is $0,1,y+d$ or $y+d-1$. A minus with $u<q$ outputs zero; a coupling cut with $u\ge q$ outputs $y+d-1$ with y unchanged. Plus cuts output one or $y+d$. Let

$$
\mathcal T=\{nt-k:0\le k\le n\le H\},\qquad
\mathcal C=(\{0,1,d,d-1\}\cup\{x_0:\text{seed }(x_0,y_0)\})+\mathcal T.
\tag{212.6}
$$

These are finite sets. Every X row in a run starting at a seed, or starting with a strict cut, has active coordinate c or $y+c$ for some $c\in\mathcal C$.

There is no accumulating new coefficient alphabet at switches. After any nonempty retained U run, $x-y\ge a\ge0$, whence $x>y-r$. The next requested X step is necessarily a STRICT coupling cut. Direct substitution gives its plus image $x'=\min(1,y+d)$ with unchanged y, and its minus image

$$
x'=\max(y+d-1,0),\qquad y'=\max(y,1-d).
\tag{212.7}
$$

Thus it forgets the old active phase, and the SAME set $\mathcal C$ works for every X run.

For this finiteness proof only, group consecutive retained U pairs into maximal nonempty blocks. The executable graph retains every individual pair. In a block x is fixed and

$$
y_{\rm out}=\min(y_{\rm in}+kb,x-a),\qquad 1\le k\le N=\lceil1/b\rceil.
\tag{212.8}
$$

At its input, x is c or $y_{\rm in}+c$. A nonsaturated block adds kb. A saturated block with $x=c$ resets y to the fixed target $c-a$; a saturated block with $x=y_{\rm in}+c$ adds the positive constant $c-a$. For X-minus changes, the winning branch $u=y-r$ resets y to $1-d$. If $u=x=c$, a change is $y\mapsto\min(1,y+q-c)$ with $q-c>0$; if $u=x=y+c$, it resets to $\min(1,q-c)$. Tied winning branches agree on the native output. Capping at one is a fixed reset. Equation (212.7) covers the first X after each U block.

Consequently, at X steps and U-block boundaries, every changing y update is a positive increment from the finite alphabet

$$
\mathcal I=\{b\}\cup\{q-c>0:c\in\mathcal C\}\cup\{c-a>0:c\in\mathcal C\},
\tag{212.9}
$$

or an increase to a fixed target in

$$
\mathcal R=\bigl(\{1,1-d\}\cup\{\min(1,q-c):c\in\mathcal C\}
\cup\{c-a:c\in\mathcal C\}\bigr)\cap[0,1].
\tag{212.10}
$$

Count kb as k copies of b. With $\delta=\min\mathcal I>0$, monotonicity and $y\le1$ allow at most $\lfloor1/\delta\rfloor$ increment events along a path. Each fixed reset target can strictly increase y at most once, so there are at most $|\mathcal R|$ changing resets. Thus y is a seed/reset target plus a bounded sum from a finite alphabet. In particular a constant saturation with an arbitrarily small increase is charged to its fixed reset target; it is not falsely bounded below by $\delta$. Every U block strictly increases y, so there are at most $B=\lfloor1/\delta\rfloor+|\mathcal R|$ blocks and at most NB useful U pairs. Intermediate block rows add $jb$ for $0\le j\le N$ to finitely many inputs and keep x fixed. The X rows use (212.6), proving finiteness of every row, not just the block boundaries.

At K inputs an H can also be computed by enumerating inverse open arcs until their union covers the circle, checking endpoints and intervening cells by exact field order. Irrationality proves termination. A strict maximum-gap certificate for the rotated endpoints is another sufficient terminating test. The algorithm may instead expand exact successors without computing H: the proven finiteness guarantees termination. No unrepresented-real algorithm is claimed. $\square$

### 212.3. Counted letters, every reset, and equality recognition

Proof of Theorem 212.1. In the simultaneous tie, if $D\le0$ use Theorem 211.2's direct value. Otherwise let P be all positive-price Y-plus labels, $c=\min_{i\in P}c_i$ and $J=\lfloor D/c\rfloor$. If P were empty, all Y labels would have angle b and excess at least $1/3$ by the pure-Y formula; then $D_i=1/3-a_i\le0$, contrary to $D>0$. Thus c is defined and positive. X is uncounted in this tie. Lemma 211.1 bounds any renewal with more than J counted occurrences strictly below p. Equality at the budget floor remains retained.

At level zero take the COMPLETE useful closure of C under Lemma 212.3. From EVERY vertex at level $j<J$, take EVERY positive-price Y-plus successor at level $j+1$ and close their finite seed list completely under the same X and guarded U maps. Keep equal rows at distinct counter levels separate. Keep both X arcs and every useful U arc at each level, all permitted counted arcs, and EVERY original Y-minus from EVERY vertex back to $(0,C)$, with its own native gain. This finite graph has pair-duration one on every arc, physical duration two. All vertices are actually reachable from C; a counted letter can change the row arbitrarily within the square, which is why closure from every finite seed list was proved.

Compute its maximum cycle mean $\mu$ in ordered K and set $\lambda=\max(p,\mu)$. Every retained renewal is a closed graph walk. Every renewal over the count budget has mean at most p. For a renewal within budget, first replace dominated zero-price pluses, then use Lemma 212.2. Its retained renewal is in the graph, with the same counted occurrences and final reset. Equation (212.4) proves its original mean is at most $\lambda$. These cover ALL renewal lengths. Conversely p has a pure attaining tail, and an attaining graph cycle is an actual conditional-row cycle reachable by a finite path from C. The renewal identity (211.3) therefore gives exactly $\lambda$.

This is also a terminating certificate when $\lambda=p$. A finite graph with no positive cycle at weights $g-p$ admits a potential v with $g(u,w)+v_u-v_w\le p$ on EVERY arc: take longest centered paths from an added zero source, deleting nonpositive cycles. A finite cycle-mean algorithm decides this condition and finds an attaining cycle when $\mu>p$. All cycle means are sums in K divided by positive integers, so exact coefficients and all closed comparisons terminate. Neither membership plus approximation nor a search for a strict incumbent is being substituted for equality recognition.

For completeness, the all-length renewal upper bound gives every square pair word of length k a gain at most $k\lambda+O(1)$: complete renewals use their proved bound with no constant per renewal, and the initial/final incomplete parts use the common bias of §210.2. Three constant Bob-vertex paths and the zero diagonal sums of all critical matrices and R give $\lambda\le0$; also $\lambda\ge p_X\ge-t/3>-1/3$.

The physical transfer preserves the original clock and scope. Preparation-return pairs are dominated entrywise by LL at the SAME duration; an unmatched final preparation is dominated by L using the free Alice terminal. Fee ten suffices for every label. To bound arbitrary loop interleavings without charging an error per loop, every entry of the X-minus pair matrix is greater than $-1$, since its critical entries are at least $-r-2(1-t)/3>-1$ and R is nonnegative. Replace l loops by these pairs, improving the full row and changing physical length from n to $n+l$. If necessary add a hypothetical final R; it preserves the terminal minimum. The no-loop upper bound is $(n+l+\epsilon)\lambda/2+O(1)\le n\lambda/2+O(1)$, with $\epsilon\in\{0,1\}$, because $\lambda\le0$. The constant is independent of l.

From Alice B retain the forced initial R. From a singular Bob start, the literal first pair or L gives one of finitely many square seeds. For lower attainment L or RL gives a common finite constant row; one Y-minus reaches C and a finite graph path reaches the attaining cycle. If p wins, use the prior pure period and bounded comparison of finite rows. An unmatched final critical edge has the same minimum after its hypothetical return. Every partial final period has bounded length and cost, permitted by free terminals. These bounded corrections give $H_n=n\lambda/2+O(1)$ for all physical n and all stated starts, uniformly over their finitely many conventions. The entire argument concerns whole responding Bob paths through actual intermediate vertices. It never restarts Bob at a renewal or period boundary. This proves Theorem 212.1. $\square$

### 212.4. Exact tied replays and independent stress cases

**Proposition 212.4 (Strict and equality certificates inside the formerly residual tie).** Put

$$
t=\sqrt2/2,\quad r=8/25,\quad
p=2/9-\sqrt2/6,\quad b=\sqrt2/2-2/3,\quad a=19/50.
\tag{212.11}
$$

Then $1/3+b<a<t-r$. Add a second Y label $(b_1,b_1+a_1)$. For $(b_1,a_1)=(9/10,0)$ the exact physical value is $7/80-\sqrt2/16>p/2$, attained by $(Y_*^+R)^3Y_1^-R$ of physical length eight. For $b_1=9/200$ and $a_1=107/1125+\sqrt2/6$, the exact value is $p/2=1/9-\sqrt2/12$, attained by $X_-RX_+RX_-R$ after a finite entry. Both are original fifteen-letter games; the equality case has $D=1/1000>0$. In both, $e=t-r-a$ satisfies $0<e<1-t$, $b\ge e$, and $e/(1-t)=3\sqrt2/10-2/5\notin\mathbb Q$. Thus Theorem 208.4 gives dense actual unpruned rows in these very games, alongside their finite useful optimizers.

Proof and finite evidence. Direct exact reconstruction of each X-boundary graph gives six states and Karp mean p. The pure-Y formula gives $p_* =p$ and $p_1<p$ in both cases. The budget is $J=0$. Complete useful closure gives 1,490 vertices and 6,698 arcs in each graph, deleting 752 unhelpful U transitions. Independent exact potentials verify every arc at the stated rate. The eight-edge product at C and six-edge product at $(0,t-r,1)$ respectively satisfy the full row eigenidentity and all nine whole-period endpoint inequalities. Theorem 212.1 and the graph bounds prove the all-length assertions.

The independent checker also completes two counter-level stress fixtures: keep (212.11), set $\varepsilon=1/100$, $b_1=b+\varepsilon$ and $a_1=1/3-(J+1)\varepsilon/3$ for $J=1,2$. Exact pure-Y comparison retains the same base p, and $D=Jc_1$ holds exactly. Complete graphs have layer sizes $(1490,4510)$ and $(1490,4445,10115)$, hence 6,000/16,050 vertices and 27,584/74,965 arcs. These tests exercise counted-letter images followed by fresh complete useful closures at the CLOSED budget contacts; no cutoff on uncounted word length is used.

Across the strict/equality fixtures, 2,386 exact whole-renewal replays test scan-time row dominance after prior deletions, including long words with many X cuts and counted pluses. Closed X/plus guard contacts, scalar gains, all preparation dominations, singular/free first rows, physical alphabets and unmatched-edge minimum preservation are checked from literal matrices. These finite checks supplement the universal closure and renewal proofs; they do not infer the all-length quantifier from sampled lengths. $\square$

### 212.5. Attribution, preservation and remaining questions

The supplied [author proof](../../../replay/q61-useful-plus/author/proof.txt) owns the centered deletion and finite useful-plus closure, together with the general optimizer proof and the strict/equality fixtures. It is preserved verbatim with SHA-256 `8abd9d504d8bf1ae12e9f37ce3a74a6e290604e350d38b6e160f182fbdd906c6`. Its [standalone replay](../../../replay/q61-useful-plus/author/replay.py), exact results and static certificates are preserved under `author/`. Sections 208–211 and their authors retain the literal physical maps, single-X closure, monotone bias, renewal bound, pure rates, standard finite cases, dense-row obstructions and physical transfer. Meyerovitch and Young retain authorship of the original game and questions. The arXiv material retains its source license; these repository contributions use the repository's Apache-2.0 license.

This publication contributes a separate mathematical audit after reading those inputs, the explicit nonpositive-excess/equality comparison (212.4), integration with every counter level and original reset, and an [independently implemented checker](../../../replay/q61-useful-plus/independent_check.py). It imports no author or preceding repository checker and computes the native strict/equality potentials independently. The [provenance manifest](../../../replay/q61-useful-plus/provenance.json) pins the supplied and independent artifacts and captured results. Run `python3 -B independent_check.py`, `python3 -B author/replay.py --fixture strict` and `python3 -B author/replay.py --fixture equality` from that bundle, with assertions enabled. Author replays regenerate their own result/certificate files. No model-diverse or separate-human review is claimed.

The new conclusion supplies BOTH exact finite-time output and K membership on the precise §211 physical family, including its remaining arbitrary simultaneous tie. It does not supply an algorithm or membership theorem for arbitrary primitive graph pairs in the paper's Q6.1. Q6.2 and a finite deterministic evaluator of every original word score remain outside the claim. In particular the dense unpruned rows and every-word residual obstructions of §§208 and 211.4 are compatible with this optimizer: deletion changes lengths and individual words. Native ingestion leaves these ordinary proof candidates outstanding; no Lean/kernel proof or frozen acceptance is asserted.

## 追加锚（本行以下为增补区）

## 213. Two below-angle native returns and a fixed-clock state obstruction

This append follows §212 at immutable Theory pin `0cd8590f32d08535a146314c7bc7ae3e8baa0569`. It refutes the proposed extension of Lemma 208.1 from one below-angle orientation to two, while retaining the original physical family. It does not change §212's useful-plus optimizer. Meyerovitch and Young retain authorship of the game and [Questions 6.1–6.2 in arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1#S6). Their §4 displayed formula maximizes over Alice's whole walk before minimizing over Bob's whole responding walk. This section preserves that offline order and distinguishes word scores, itinerary rates and the optimized game value.

### 213.1. Literal matrices and a nonempty open chamber

Keep eleven duration-one Alice edges: four critical letters $X_+,X_-,Y_+,Y_-:A\to B$, forced $R:B\to A$, loop $L:A\to A$, and the five preparations of §208.1. Bob has all nine ordered transitions on $0,1,2$. For local indices $(0,\mathrm{active},\mathrm{parked})$, angle $\theta$, toll $u$, and $a=\theta$ or $\theta-1$, the exact critical matrix is

$$
M(a)_{ij}=C(a)_{ij}+(-a,2a,-a)_j/3,\qquad
C(a)=\begin{pmatrix}0&\min(1,1-a)&1\\-\max(0,-a)&0&1\\0&-u&0\end{pmatrix}.
\tag{213.1}
$$

Use $(\theta,u)=(t,r)$ for X and $(b,v)$ for Y, exchanging indices $1,2$ in BOTH rows and columns of each Y matrix, including shifts. Keep

$$
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
\tag{213.2}
$$

Each of four preparations replaces $-u$ in C by $1$ and subtracts $10$ from every entry; the fifth is $U_I=R-10:A\to B$. None of their 45 costs is changed or removed. Original/core Alice adjacencies are $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}1&4\\1&0\end{smallmatrix}\right)$, whose squares are positive; Bob's adjacency is already positive. For a whole word w, define $T_e(S)_j=\min_i(S_i+M_e(i,j))$ and $F(w;S)=\min_jT_w(S)_j$. Free Bob start is zero; a prescribed start has one zero and two infinities. Normalization subtracts a common scalar only.

Write $d=t-r$, $e=b-v$, $c=3b-2$, $h=1-d-e$, $W=c+h$. The chamber consists of

$$
\begin{aligned}
&0<r<t<1,\quad 0<v<d<b<1,\quad c>0,\quad h>0,\\
&\ell>\max(0,1-b,1-2t+r,2-2b-d),\\
&\ell+h<\min(2-2b-v,3-3b-d),\quad \ell+W<1-d,\\
&d-v<1-b,\quad 1-b+d+t<1,\quad b+v<1-b+d+t,\\
&t<2b-1,\quad c<2t,\quad \ell<2b-1<\ell+W.
\end{aligned}
\tag{213.3}
$$

These strict comparisons define an open set in $(t,r,b,v,\ell)$; the fixture below proves it nonempty. Irrationality assumptions used later are additional arithmetic conditions, not an assertion that irrationality itself is open.

### 213.2. Physical products, endpoint contacts and actual entry

**Lemma 213.1 (Native return identities on closed intervals).** Under (213.3), put $\mathcal L(z)=(0,z+d,z)$ and let $[a]=aR$ denote an actual TWO-edge pair. Define

$$
I=[X_+],\quad P=[Y_-][Y_+][X_+][Y_-][X_+],\quad
M=[Y_+][Y_-][X_+][X_+][X_+].
\tag{213.4}
$$

Then $|I|=2$, $|P|=|M|=10$, and, with $g_I=-t/3$, $g_P=(2-3b-2t)/3$, $g_M=(1-2b-3t)/3$,

$$
\begin{aligned}
T_I\mathcal L(z)&=g_I\mathbf1+\mathcal L(z),&&\ell\le z\le\ell+W,\\
T_P\mathcal L(z)&=g_P\mathbf1+\mathcal L(z+c),&&\ell\le z\le\ell+h,\\
T_M\mathcal L(z)&=g_M\mathbf1+\mathcal L(z-h),&&\ell+h\le z\le\ell+W.
\end{aligned}
\tag{213.5}
$$

At $z=\ell+h$, P and M have distinct physical output phases $\mathcal L(\ell+W)$ and $\mathcal L(\ell)$. Actual entry $E=IP$ from zero has $|E|=12$, normalized output $\mathcal L(z_0)$ with $z_0=2b-1$, and $F(E;0)=-t-1/3$. The same legal suffix $S=[X_-]$ on the entire closed chart interval satisfies

$$
T_S\mathcal L(z)=(f(z),f(z),z+(1-t)/3),\quad
f(z)=z+d-1+(1-t)/3.
\tag{213.6}
$$

Proof. In local coordinates, the critical raw rows directly from (213.1) are $-\theta/3+(0,\min(x+\theta,1,y+\theta-u),y)$ for plus, and $q/3+(\min(0,x-q),\min(x,y-u)-q,y)$ for minus, where $q=1-\theta$. Taking the true minimum and applying R gives (208.3). For a Y letter its active coordinate is the SECOND global coordinate, its parked coordinate the FIRST. Thus the global Y decrease in the following ledger is compatible with local parked monotonicity.

The successive normalized global $(X,Y)$ pairs for P are

$$
(z+d,z)\to(z+d,z+b-1)\to(z+d,z+2b-1)\to(1,z+2b-1)
\to(1,z+c)\to(z+c+d,z+c).
\tag{213.7}
$$

The first minus has old-active minimum since $d>v$ and $z>1-b$. The next plus's advance is below its coupling alternative since $d>v,b<1$, and below one since $z<2-2b-v$. Both alternatives at the first X-plus exceed one by the two lower bounds on $\ell$. The second Y-minus has $z+2b-1<1-v$ and positive output $z+c$. Last X-plus takes $z+c+d<1$ by $z<3-3b-d$. All rows are square. Critical gains are $(1-b)/3,-b/3,-t/3,(1-b)/3,-t/3$; every R fixes the square row with zero gain.

For M the first three pairs give $(z+d,z)\to(z+d,1)\to(z+d,z-h)\to(z-h+d,z-h)$; the last two X pairs fix the result. The initial Y-plus has BOTH advance $z+b>1$ and coupling $z+1-h>1$, the latter by $z\ge\ell+h>h$. Y-minus takes $z+d-v<1$ with positive output $z-h\ge\ell$. X-plus takes $z-h+d<1$, below its other alternative by $t+h>0$. Critical gains are $-b/3,(1-b)/3,-t/3,-t/3,-t/3$. Every minus in these two ledgers has zero normalization correction. I is its coupling cap $z+d<1$.

The entry's six pair outputs are $(d,0)$, $(d+1-b,0)$, $(d+1-b,b)$, $(d+1-b+t,b)$, $(d+1-b+t,2b-1)$, $(d+2b-1,2b-1)$. The last line of (213.3) and its entry inequalities select these minima; the first Y-minus gain is $-2(1-b)/3$. Summing all gains gives $-t-1/3$. For S, $u_0=\min(z+d,z-r)=z-r$ and $\beta=1-d-z>0$, proving (213.6), including its full raw third column. All strict chamber comparisons hold at the indicated closed endpoints. $\square$

At the fixture, an especially short independent certificate replaces interval splitting. For any exact full product Q, column j on $\mathcal L(z)$ is $\min(A_j,z+B_j)$, where $A_j=Q_{0j}$ and $B_j=\min(d+Q_{1j},Q_{2j})$. It is nondecreasing and 1-Lipschitz. Equality at both interval endpoints with a proposed affine function of slope zero or one forces equality throughout. The [independent replay](../../../replay/q61-two-below-native/independent/replay.py) reconstructs all matrices from (213.1), multiplies all nine endpoint pairs, and performs eight exact endpoint tests for I,P,M,S, retaining both contact outputs. Its [native ledger and products](../../../replay/q61-two-below-native/independent/result.json) record every column competitor at every physical edge and the entry. The [independent audit](../../../replay/q61-two-below-native/independent/audit.txt) resolves precisely the local/global normalization question in the supplied [Pro verdict](../../../replay/q61-two-below-native/author/oracle-answer.txt).

### 213.3. Exact fixture and infinite preparation-free reachability

**Theorem 213.2 (Two individually finite orientations have infinite joint closure).** Set $s=\sqrt2$ in its positive embedding and

$$
t=\frac14+\frac{2s}{15},\quad r=\frac15,\quad
b=\frac12+\frac{s}{5},\quad v=\frac1{25},\quad\ell=\frac13.
\tag{213.8}
$$

These satisfy every strict chamber comparison. Here $c=-1/2+3s/5$, $h=49/100-s/3$, $W=-1/100+4s/15$, $z_0=2s/5$, and

$$
\alpha=\frac cW=\frac{28350-11460s}{12791}\notin\mathbb Q.
\tag{213.9}
$$

From actual zero, the preparation-free core has infinitely many normalized reachable rows, whose closure contains every $\mathcal L(z)$ for $\ell\le z\le\ell+W$, although each orientation separately has finite closure from every finite square seed list by Lemma 208.1.

Proof. Exact rational/squared-integer comparisons verify (213.3); all positive slacks are saved in the independent certificate. Both t and b are irrational below-angle inputs, and the nonzero s coefficient in (213.9) proves irrationality. From the actual entry choose P below $\ell+h$ and M at or above it. Each step uses ten physical edges, and

$$
z_j=\ell+W\{\eta+j\alpha\},\qquad \eta=(z_0-\ell)/W\in(0,1).
\tag{213.10}
$$

Irrational rotation is distinct and dense. The circle is only a coordinate device; it does not identify native endpoint rows. This refutes the proposed unrestricted two-axis extension of single-axis finite closure. M decreases both global coordinates by $h>0$, so §212's nondecreasing-parked proof does not extend to this family. No existing mixed-quadrant theorem is contradicted. $\square$

### 213.4. Same-clock residuals and quantitative approximation

**Theorem 213.3 (Deterministic additive state lower bounds with the exact clock).** At (213.8), for each $k\ge1$ there are $k+1$ actual prefixes $u_0,\ldots,u_k$ of the SAME physical duration $n_k=12+10k$, all from A to A, distinguished by the common two-edge suffix S. Any deterministic additive word scorer preserving every legal word score, with arbitrary real weights and even arbitrary dependence on elapsed physical time, requires $N(n_k)\ge k+1$ control states. For uniform absolute word error $\varepsilon$, write $\delta_k=\min_{i<j}|z_i-z_j|$. Then

$$
\begin{aligned}
N(n_k)&\ge\left\lceil\frac{k+1}{1+\lfloor4\varepsilon/\delta_k\rfloor}\right\rceil,\\
\varepsilon<\frac1{504000k}&\quad\Longrightarrow\quad N(n_k)\ge k+1.
\end{aligned}
\tag{213.11}
$$

A uniform bound N for all times also obeys $N\ge\lceil W/(4\varepsilon)\rceil$ for $\varepsilon>0$. The scorer's unbounded additive score is an accumulator, not an additional register that its transition function may inspect.

Proof. Take E, the first j rotation macros, then $I^{5(k-j)}$. Equation (213.5) preserves phase $z_j$ and retains the nonzero idle gain. Duration is exactly $12+10j+2\cdot5(k-j)=12+10k$. By (213.6),

$$
F(u_jS;0)-F(u_j;0)=f(z_j).
\tag{213.12}
$$

Same-state predicted residuals agree: accumulated weights cancel, including state/time terminal outputs. Both prefixes have time $n_k$ and both extensions time $n_k+2$. Exact scores therefore separate all phases; uniform word error gives within-state residual diameter at most $4\varepsilon$. The empty suffix fixes additive offsets.

For $j>i$, put $m=j-i$ and $n=\lfloor\eta+j\alpha\rfloor-\lfloor\eta+i\alpha\rfloor$, so $0\le n\le m$. Then

$$
z_j-z_i=mc-nW=\frac{-150m+3n+(180m-80n)s}{300}.
\tag{213.13}
$$

The numerator is a nonzero algebraic integer. The difference's absolute norm is at least $1/90000$; its absolute conjugate is at most $(150+180s)m/300<7m/5$. Hence $|z_j-z_i|>1/(126000m)\ge1/(126000k)$, giving (213.11). Sorting each state's phases gives its packing bound. For uniform N, take the closed convex hull of each state class at each k; lengths are at most $4\varepsilon$. Sort the at most N intervals and extract convergent endpoint lists in the compact chart interval. Nested phase lists are dense, so the limiting intervals cover $[\ell,\ell+W]$ and $W\le4N\varepsilon$. This permits assignments changing with k. The independent replay checks 129 actual padded prefixes at time 1292 and their exact minimum separation $155/4-137s/5$, supplementing the all-k proof. $\square$

### 213.5. Itinerary rates, a strictly better periodic word and all starts

**Proposition 213.4 (Actual rates without an optimality claim).** In the original eleven-edge game at (213.8), the chosen rotation itinerary has, at EVERY physical horizon, score $n\rho+O(1)$, where

$$
\rho=\frac{hg_P+cg_M}{10W}
=-\frac{45581}{767460}-\frac{4504s}{2877975}.
\tag{213.14}
$$

An actually entered periodic tail P has rate $r_P=-13s/450>\rho$. For every independently prescribed/free Alice/Bob start, with free terminals, the original optimized horizon scores satisfy $H_n\ge nr_P-O(1)$, and therefore $V\ge r_P>\rho$. Neither itinerary rate is asserted equal to V.

Proof. Here $g_P=-13s/45$, $g_M=-1/4-4s/15$. The number of M macros is $N_k=\lfloor\eta+k\alpha\rfloor$, so $G_k=kg_P+N_k(g_M-g_P)$ and $G_k-10k\rho=(N_k-k\alpha)(g_M-g_P)$, with $|N_k-k\alpha|<1$. Fewer than ten remaining finite-cost edges give the all-horizon statement. Irrational macro frequencies and their distinct fixed-length spellings give an aperiodic tail.

The periodic competitor needs a separate native product: $e=b-v$ is outside P's interval in (213.5). Exact multiplication gives normalized $T_{EP}(0)=\mathcal L(e)$ at time 22, $F(EP;0)=-7/12-19s/45$, and $T_P\mathcal L(e)=\mathcal L(e)+g_P\mathbf1$. Thus EP followed by P forever has rate $r_P=g_P/10$. The corrected identity is

$$
g_P-g_M=\frac{1-b+t}{3}=\frac14-\frac{s}{45}>0.
\tag{213.15}
$$

Since c,h are positive, (213.14) is a strict weighted average of $g_P/10$ and $g_M/10$, so $r_P>\rho$. This corrects the local comparison $(b+t-1)/3$ in the preserved author snapshot, without altering its products or conclusion.

For prescribed Bob starts, prepend L at A or RL at B. These send even a singular row to a constant row with its true scalar, then E reaches the same phase. Common-clock times become $13+10k$ and $14+10k$, and periodic entry times 23 and 24. Free Alice start may choose A. All twelve reset combinations are checked. Fixed prefixes and fragments preserve rates and provide every physical horizon; the available preparations cannot invalidate a lower bound. Every product minimizes over whole legal responding Bob paths, not concatenations of independently restarted responses. $\square$

### 213.6. Attribution, immutable evidence and formalization scope

The supplied research author owns the two-below-angle chamber, entry and return construction, arithmetic separation and rates. Their [proof snapshot](../../../replay/q61-two-below-native/author/proof.txt), SHA-256 `15400d168b12c753bb53cb26852eeca323411a46d4b6b726483bd3dd12ba5ae7`, is preserved verbatim, including the original erroneous comparison; (213.15) and the [linked correction](../../../replay/q61-two-below-native/correction.txt) supply the local correction without rewriting author bytes. Their native replay and transition certificate are retained separately. Sections 208–212 retain the native maps, single-axis lemma and preceding dense-row methods; continuation I §66 already has a fixed-clock residual method for a different prepared family. Meyerovitch and Young retain the source game and questions. The pinned arXiv v1 PDF/text hashes and exact Theory source hashes are in the [publication provenance](../../../replay/q61-two-below-native/provenance.json); source licenses remain unchanged, and repository contributions use Apache-2.0.

This publication adds the independent endpoint proof, physical normalization ledger and explicit scope checks. It is a context-informed independent audit, not a claim of blind or model-diverse consensus. Run `python3 -B replay/q61-two-below-native/independent/replay.py`; it uses standard-library exact arithmetic and no author imports, retains all eleven native matrices, and verifies both closed contact outputs, entry, common suffix, starts and the separate periodic eigenrow. The archived [audit and ledger](../../../replay/q61-two-below-native/independent/audit.txt) resolve the Pro transition question without relying on its unperformed native replay. The symbolic chamber is proved above independently of the finite fixture's endpoint test.

The formalization targets are Lemma 213.1, Theorems 213.2–213.3 and Proposition 213.4 with their exact physical hypotheses, clocks, scalar gains, endpoint contacts and offline Bob semantics. They are ordinary proof candidates pending Lean/kernel verification. A finite nondeterministic min-plus evaluator or a real row register is not excluded; an optimized-value-only quotient is not refuted. The unrestricted Q6.1 algorithm and field-membership questions, and Q6.2, remain outside this result. A nonoptimal aperiodic itinerary cannot decide them.

## 追加锚（本行以下为增补区）

## 214. Exact optimization in the original two-below-angle family, including a closed zero-rate face

This append follows immutable Theory pin `f7793740bb84fe42c7b0242c5f57b55d00445f38`. It determines the optimized value left unidentified in §213, without changing any previous bytes or claims. The actual version-specific source is Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, submitted 22 March 2026, CC BY 4.0. Its [§4, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) defines the offline order: maximize Alice's entire legal walk, then minimize Bob's entire responding walk. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) asks for a terminating exact algorithm and field membership for arbitrary primitive graph pairs with $\mathbb Q(\sqrt2)$ payoffs. The theorem below answers those two tasks on an explicit four-parameter subfamily, including equality at zero. Arbitrary Q6.1 remains outstanding.

### 214.1. Literal original game and two certified closed domains

Keep Bob's complete directed graph on $0,1,2$, including loops, and all eleven duration-one Alice edges: four critical edges $X_+,X_-,Y_+,Y_-:A\to B$, five charged preparations $A\to B$, the compulsory return $R:B\to A$, and $L:A\to A$. For local indices $(0,\mathrm{active},\mathrm{parked})$, angle $\theta$, toll $u$, and $a=\theta$ or $\theta-1$, set

$$
C_u(a)=\begin{pmatrix}0&\min(1,1-a)&1\\-\max(0,-a)&0&1\\0&-u&0\end{pmatrix},\qquad
M(a)_{ij}=C_u(a)_{ij}+(-a,2a,-a)_j/3.
\tag{214.1}
$$

X uses $(\theta,u)=(t,r)$; Y uses $(b,v)$ and exchanges indices $1,2$ in BOTH rows and columns, including the shifts. The return and loop are

$$
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
\tag{214.2}
$$

Each critical preparation replaces the local entry $-u$ in $C_u$ by $1$, retains its shifts, and subtracts $10$ from every entry; the fifth is $U_I=R-10$. Thus all 99 original payoffs are retained. Original/core Alice adjacencies are $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}1&4\\1&0\end{smallmatrix}\right)$, whose squares are positive; Bob's adjacency is positive. These are the original primitive graphs, with the original physical clock.

Write $s=\sqrt2>0$, $\ell=1/3$ and

$$
p_0=(t_0,r_0,b_0,v_0)=\left(\frac14+\frac{2s}{15},\frac15,\frac12+\frac{s}{5},\frac1{25}\right).
\tag{214.3}
$$

Define two CLOSED real parameter domains:

$$
\begin{aligned}
\mathcal B&=\{(t,r,b,v):\|(t,r,b,v)-p_0\|_\infty\le1/16000\},\\
\mathcal E&=\{(t,r,b,v): |t-t_0|,|r-r_0|,|v-v_0|\le10^{-7},\quad18/23\le b\le b_0+10^{-7}\}.
\end{aligned}
\tag{214.4}
$$

They overlap in a full-dimensional center neighborhood. Every point satisfies every strict comparison (213.3), so both orientations remain in the two-below-angle chamber. No conclusion is extrapolated to the rest of that chamber.

For a conditional Bob row with at least one finite entry, use

$$
T_e(S)_j=\min_i(S_i+M_e(i,j)),\quad F(w;S)=\min_jT_w(S)_j,\quad
H_n=\max_{w\text{ legal},\ |w|=n}F(w;S_{\rm initial}).
\tag{214.5}
$$

Free Bob start means $S_{\rm initial}=0$; prescribed start means one zero and two $+\infty$ entries. Alice's start is independently prescribed at A or B, or free; both terminals are free. Dynamic programming in (214.5) follows by splitting a whole responding walk at its final edge. It preserves all Bob endpoints and never restarts Bob between blocks.

**Theorem 214.1 (Exact original optimized value and all starts).** At every real parameter point in $\mathcal B\cup\mathcal E$, for all twelve independently prescribed/free Alice/Bob start conventions,

$$
H_n=nV+O(1),\qquad V=\frac{18-23b}{138}=\frac3{23}-\frac b6.
\tag{214.6}
$$

The error is uniformly bounded on these compact domains and over the start conventions. On $\mathcal B$ the stronger explicit bounds hold for EVERY integer $n\ge0$:

$$
nV-3\le H_n\le nV+\frac12.
\tag{214.7}
$$

On $\mathcal E$ only the independently verified bounded-error statement is asserted here. In particular the entire closed face $b=18/23$ has $V=0$. At the center, $V=13/276-s/30<0$, strictly exceeding the earlier periodic lower rate $-13s/450$ of Proposition 213.4. The same value holds in the unchanged six-edge core.

For represented inputs in $K=\mathbb Q(s)$, write $b=\beta_0+\beta_1s$, with rational coefficients. A complete exact output is

$$
(V_0,V_1)=\left(\frac3{23}-\frac{\beta_0}{6},-\frac{\beta_1}{6}\right),\qquad
V\le z\ \Longleftrightarrow\ 18-23b\le138z.
\tag{214.8}
$$

Thus membership in the displayed domains, both output coefficients, and comparison with every represented CLOSED threshold $z\in K$, including equality, terminate using exact field arithmetic in the positive embedding. For this fixed certificate these tasks have polynomial bit complexity in the rational input lengths. This is an algorithm for the specified family; the real-parameter identity does not assert an arbitrary exact-real input algorithm.

### 214.2. A whole-word upper certificate and physical duration reductions

Proof of Theorem 214.1. Put $\lambda=2V=6/23-b/3$ and let $A_e=M_e\otimes R$ be the literal min-plus product for each critical pair $[e]=eR$. The portable replay directory [q61-affine-optimum](../../../replay/q61-affine-optimum/) contains two finite certificates obtained independently: the author's embedded rational affine columns and paths in [author_replay.py](../../../replay/q61-affine-optimum/author_replay.py) for $\mathcal B$, and the coordinator's [affine_certificate.json](../../../replay/q61-affine-optimum/affine_certificate.json) for $\mathcal E$ and its center subbox. Each has 33 columns $c_j$, including the zero column. Every coordinate is a rational affine form in the order $(1,t,r,b,v)$.

For EACH column j and EACH critical label e, ONE dominator $D_e(j)$ is chosen before considering the three input coordinates. For each input coordinate i, its stored pair $(k,l)$ is an actual Bob path $i\to k\to l$, satisfying

$$
M_e(i,k)+R(k,l)+(c_j)_l\le\lambda+(c_{D_e(j)})_i.
\tag{214.9}
$$

These are 396 inequalities per certificate. The exhibited paths need not minimize. Since the actual pair minimizes over all nine paths, (214.9) implies $A_ec_j\le\lambda\mathbf1+c_{D_e(j)}$. Set

$$
\Phi(S)=\max_j\min_i(S_i+(c_j)_i).
\tag{214.10}
$$

The zero column and uniformly bounded columns give $\min S\le\Phi(S)\le\min S+C$, also for singular rows. Associativity of finite path minima, with the SAME incoming Bob coordinate retained, gives

$$
\Phi(T_{eR}(S))=\max_j\min_i(S_i+(A_ec_j)_i)\le\lambda+\Phi(S).
\tag{214.11}
$$

Hence every m-pair word has score at most $m\lambda+\Phi(S)$. This bounds Alice's entire outer maximum at all lengths; it uses neither forward reachable-row finiteness nor an interchange of the two players' choices.

The continuum checks are exact. For $f=f_0+f_tt+f_rr+f_bb+f_vv$, its minimum on $\mathcal B$ is

$$
f(p_0)-\frac{|f_t|+|f_r|+|f_b|+|f_v|}{16000}.
\tag{214.12}
$$

On $\mathcal E$, choose $b_*=18/23$ if $f_b\ge0$, otherwise $b_*=b_0+10^{-7}$; the minimum is

$$
f(p_0)+f_b(b_*-b_0)-10^{-7}(|f_t|+|f_r|+|f_v|).
\tag{214.13}
$$

Both expressions lie in K. Opposite signs in $a+bs$ are decided by exact rational square comparison; no floating-point tolerance decides an inequality. Zero identities and path ties are retained, including all boundary contacts. The larger-box replay finds 102 identically zero upper slacks and 294 strictly positive ones. The independent replay checks the coordinator certificate without importing its discovery or author code; [extended_verify.py](../../../replay/q61-affine-optimum/extended_verify.py) changes only the domain minimum (214.13) and the rate test from negative to nonpositive.

The original preparations and loops require physical comparisons. Every preparation U satisfies $U\le L$ and $U\otimes R\le L\otimes L$, entrywise on both domains: a preparation entry is at most $-7$, and the return's diagonal is zero. Thus a preparation-return may be replaced by LL at the SAME duration; a final unmatched preparation may be replaced by L because Alice's terminal is free. Prefix/suffix monotonicity preserves this comparison, including singular Bob starts. Conversely core words are original words, so original and core optimized scores agree at every horizon.

For the remaining loops, $L\le M_{X_-}\otimes R$ holds because EVERY literal $X_-$ entry exceeds $-1$ and EVERY return entry is nonnegative. The independent verifier checks all 27 paths. Exhibiting only one expensive path would not prove this lower bound on a minimum. Replace each of q loops by $[X_-]$, increasing the row and adding q physical edges. Retain the actual initial row $S'=S$ at A or $S'=T_R(S)$ at B; let $\delta\in\{0,1\}$ mark that forced initial R. Complete an unmatched final critical edge by R if needed, marking $\epsilon\in\{0,1\}$; R preserves the true minimum. The resulting pair word has

$$
2m=n-\delta+q+\epsilon\ge n-1.
\tag{214.14}
$$

Throughout $\mathcal B$, $\lambda<0$; throughout $\mathcal E$, $\lambda\le0$. Therefore its upper bound $m\lambda+\Phi(S')$ is at most $nV+O(1)$ uniformly. This duration argument remains valid at $\lambda=0$ and includes arbitrary loop counts, preparations and odd horizons.

For the sharper bound on $\mathcal B$, the author's columns satisfy $\min S\le\Phi(S)\le\min S+1/3$ and $\Phi(0)=0$. Thus $\Phi(T_L(S))=\min S-1\le\Phi(S)-1$. If a core word starting at A has k pairs after hypothetically completing its final critical edge, l loops and final-completion indicator $\epsilon$, its real length is $n=2k+l-\epsilon$ and

$$
F(w;S)\le k\lambda-l+\Phi(S)\le(n+\epsilon)V+l(-1-V)+1/3\le nV+1/3.
\tag{214.15}
$$

Here $-1/6<V<0$ on the entire larger box. At B the initial R preserves minimum zero, giving $H_n\le nV+1/3-V<nV+1/2$. Empty horizons and free Alice starts obey the same bound. These numerical column/slope checks are part of the larger-box replay and are not presumed for $\mathcal E$.

### 214.3. Legal 46-edge periods and every physical horizon

For $\mathcal B$, the author's attaining period and comparison row are

$$
\begin{aligned}
Q_a&=[Y_+][Y_-]^3[Y_+][Y_-]^4[Y_+][Y_-]^3[Y_+][Y_-]^4[Y_+][Y_-]^4,\\
S_a&=(0,1,9b-7-v),\qquad T_{Q_a}(S_a)=S_a+23\lambda\mathbf1.
\end{aligned}
\tag{214.16}
$$

There are 23 pairs, hence 46 physical edges. The replay checks all 414 predecessor comparisons at the individual physical edges and the affine eigenidentity, plus all 141 inequalities $(T_{Q_a[1:j]}S_a)_i-jV\ge-1$, $0\le j\le46$. Its complete central min-plus product is also reconstructed and its eight simple Bob cycle means checked. Thus the minimum is over ALL legal responding walks, including intermediate competitors, rather than an assigned Bob response.

For $\mathcal E$, the independently certified period $Q_c$ has signed pair spelling

$$
\texttt{---+----+---+----+---+-},\qquad
S_c=(0,1,b-v),\qquad T_{Q_c}(S_c)=S_c+23\lambda\mathbf1,
\tag{214.17}
$$

where each sign is the corresponding literal Y edge followed by R. The independent replay checks all 621 two-edge predecessor/intermediate competitors and the identity of every affine coefficient, throughout $\mathcal E$. Both periods have five plus and eighteen minus pairs; their total scalar gain is $5(-b/3)+18(1-b)/3=23\lambda$.

The eigenrows are comparison rows, requiring no fictitious preparation. An ACTUAL L from A, or RL from B, sends every stipulated Bob start to $-\mathbf1$. Both comparison rows have coordinates in $[0,1]$ on their respective domains. Monotonicity and common-additive equivariance sandwich the real row between two scalar shifts of the comparison row. Repeating the respective period therefore gives the lower rate V; at most 45 remaining physical edges have uniformly bounded cost on each compact domain. The actual eventually periodic words $LQ_a^\infty$, $RLQ_a^\infty$ or $LQ_c^\infty$, $RLQ_c^\infty$ give $nV-O(1)$ at EVERY horizon and all starts. No Bob reset occurs within the tail.

On $\mathcal B$, the sharper prefix inequalities following (214.16) give, after the actual prefix of length $p=1$ or 2, score at least $(n-p)V-3\ge nV-3$. For $n<p$ the empty word or initial R has score zero. Together with (214.15) this proves (214.7); together with the independent extended upper/lower bounds it proves (214.6). Dividing by n proves existence of the limiting value directly. It does not assert $H_n=nV$ or finite-horizon optimality of every period prefix. $\square$

### 214.4. Exact zero comparison coexists with dense actual residuals

**Proposition 214.2 (Zero-face separation of optimization from all-word scoring).** On the whole certified face $b=18/23$ of $\mathcal E$, Theorem 214.1 gives exact value zero with the legal periodic attaining tail (214.17). At its point $(t,r,v)=(t_0,r_0,v_0)$, the preparation-free physical game also has dense actual normalized chart rows and infinitely many distinct same-clock word residuals. In particular every deterministic additive scorer preserving ALL native word scores requires at least $k+1$ control states at physical time $12+10k$ for every $k\ge1$, even with time-dependent transitions and outputs as in Theorem 213.3.

Proof. All strict chamber comparisons (213.3) hold on this face. The SAME physical entry E, idle I and ten-edge return words P,M of Lemma 213.1 apply with their original gains and both closed contacts. At the specified point,

$$
c=\frac8{23},\quad W=c+1-t+r-b+v=\frac{1277}{2300}-\frac{2s}{15}>0,\quad z_0=\frac{13}{23},\quad \frac cW\notin\mathbb Q.
\tag{214.18}
$$

Indeed c is nonzero rational and W has nonzero s coefficient. The physically entered rotation by c modulo W is distinct and dense, with the endpoints still distinct native rows. Pad its j-th prefix by $I^{5(k-j)}$: the actual physical times all equal $12+10k$, and phase is preserved. The same literal suffix $[X_-]$ has residual $f(z)=z+d-1+(1-t)/3$ by (213.6), which separates the distinct phases. Same-state additive residuals would agree after cancellation of accumulated score; hence the state lower bound follows. This repeats the qualitative all-k argument of §213 with the new exact arithmetic, and does NOT transfer its fixture-specific numerical separation constant. The Y angle is rational here; no irrationality of that angle is assumed. $\square$

At the original center, Theorems 213.2–213.3 already give the dense orbit and deterministic all-word obstruction for the IDENTICAL game now optimized by Theorem 214.1. Neither result excludes a nondeterministic min-plus evaluator or a real row register. The 33-column potential proves a universal inequality; it is not an exact finite-state evaluator of arbitrary word scores. Thus neither the center obstruction nor the zero-face obstruction is an optimized-value impossibility theorem.

### 214.5. A downstream consequence on the unchanged physical object

**Corollary 214.3 (Zero-temperature offline-score pressure).** On $\mathcal B\cup\mathcal E$, keep the entire original eleven-edge Alice graph, free starts and free terminals. For $\beta>0$, put $Z_n(\beta)=\sum_{w\text{ legal},|w|=n}\exp(\beta F(w;0))$, counting each physical Alice word once, and let $N_n$ count those words. Both the lower and upper asymptotic normalized pressures lie in

$$
\left[V,V+\frac{\log((1+\sqrt{37})/2)}\beta\right].
\tag{214.19}
$$

Consequently their zero-temperature limits both equal V, including zero on the entire certified face.

Proof. The largest summand and the bound $Z_n\le N_n\exp(\beta H_n)$ give $H_n/n\le\log Z_n/(\beta n)\le H_n/n+\log N_n/(\beta n)$. The original primitive adjacency $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$ has Perron root $(1+\sqrt{37})/2$, so $\log N_n/n$ tends to its logarithm. Apply (214.6) and then send $\beta$ to infinity. Preparation multiplicities remain in the sum despite their score domination. This asserts neither a positive-temperature formula nor existence of its pressure limit. $\square$

### 214.6. Authorship, exact replay and remaining original scope

The Codex research author supplied the larger-box theorem, 33-column certificate, physical-prefix estimates and pressure consequence; their [proof bytes](../../../replay/q61-affine-optimum/author-proof.txt) and standalone replay are preserved verbatim. The coordinator independently derived the same value, an affine certificate on the center neighborhood, and its extension to the zero face; their [proof](../../../replay/q61-affine-optimum/coordinator-proof.txt) and [supplement](../../../replay/q61-affine-optimum/zero-face-supplement.txt) are preserved verbatim. The separate [independent audit](../../../replay/q61-affine-optimum/independent-audit.txt) approves the restricted center theorem and supplies the all-path loop justification made explicit above; its scope does not independently certify the larger-box numerical constants. The publication owner replayed both certificates, inspected the larger-box proof, and applied the independent literal verifier to (214.13). This is context-informed independent checking, with no claim of blind or model-diverse consensus.

Meyerovitch and Young retain authorship of the external question and game. The §213 contributors retain the native chamber, chart identities and residual method; earlier optimization methods retain their preceding attributions. The [provenance](../../../replay/q61-affine-optimum/provenance.json) records exact input hashes, the already archived v1 source and its metadata, certificate scopes and licenses. Source licenses are unchanged; repository additions use Apache-2.0. The source check concerns the actual v1 statement, not a global priority search or a claim about subsequent literature.

Run ordinary Python with assertions enabled, from the repository root:

```sh
python3 -B replay/q61-affine-optimum/author_replay.py
python3 -B replay/q61-affine-optimum/independent_verify.py
python3 -B replay/q61-affine-optimum/extended_verify.py
```

Only the standard library and the adjacent certificate JSON are needed; the programs write JSON to stdout and do not write files. The authoritative finite tables are embedded in the first replay and fully listed as rational coefficient vectors and actual paths in the second certificate. Observed replay outputs are publication receipts, not kernel proofs.

The formalization targets are Theorem 214.1, Proposition 214.2 and Corollary 214.3 with exactly the displayed physical matrices, quantifiers, domains, clocks, starts and closed comparisons. They remain ordinary mathematical proof candidates awaiting Lean/kernel verification; no Lean source or frozen declaration is supplied here. The remaining two-below chamber, arbitrary primitive graphs and arbitrary $K$-valued payoffs, a terminating algorithm for ALL Q6.1 inputs, and universal field membership remain outstanding. [Q6.2](https://arxiv.org/html/2603.21449v1#S6.Thmlemma2) concerns its specific shift $Y^\dagger_{(H,G)}$; an asymptotically attaining Alice period does not prove that shift sofic or settle its periodic-point question.

## 追加锚（本行以下为增补区）

## 215. The original two-below game's closed left slab and two-sided zero-rate contact

This append complements accepted §214 ([PR #1228](https://github.com/the-omega-institute/trureturing-source-theories/pull/1228), exact merge `844ba7cf3999eb4775ab91c25e3f429c152ce2d4`), preserving all earlier source bytes and claims. The original source remains Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, submitted 22 March 2026, CC BY 4.0. Its [§4, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) maximizes Alice's WHOLE legal walk before minimizing Bob's WHOLE responding walk. The displayed formula fixes Bob's graph despite an adjacent prose label typo. [Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) asks for a terminating exact algorithm and field membership for ARBITRARY primitive graph pairs and $K=\mathbb Q(\sqrt2)$ payoffs. The result below proves a further restricted input family and its contact with §214; it does not resolve those arbitrary-input quantifiers.

### 215.1. Exact value on the closed four-parameter left slab

Keep precisely the eleven duration-one Alice edges, all 99 literal payoffs, Bob's complete three-vertex graph, both-index Y permutation, five charged preparations with fee ten, and conditional-row semantics (214.1)–(214.5). No normalization removes a physical scalar or restarts Bob. Use the same $(t_0,r_0,b_0,v_0)$ from (214.3), and put

$$
\begin{aligned}
b_*&=18/23,\qquad \varepsilon=1/10000000,\\
\mathcal E_-&=\{(t,r,b,v): |t-t_0|,|r-r_0|,|v-v_0|\le\varepsilon,\quad b_*-2/100000\le b\le b_*\},\\
\mathcal E_+&=\{(t,r,b,v): |t-t_0|,|r-r_0|,|v-v_0|\le\varepsilon,\quad b_*\le b\le b_0+\varepsilon\}.
\end{aligned}
\tag{215.1}
$$

The three indicated neighborhoods vary INDEPENDENTLY; both slabs are closed. The right slab is exactly §214's $\mathcal E$.

**Theorem 215.1 (Closed left value, exact output and physical starts).** For every real parameter point of $\mathcal E_-$, every independently prescribed/free Alice start (A, B or free) and Bob start (0, 1, 2 or free), with BOTH terminals free, the original optimized horizon scores obey

$$
H_n=nV_-+O(1),\qquad V_-=\frac b3-\frac6{23}.
\tag{215.2}
$$

The error is uniform on the whole closed slab and over all twelve start conventions. The identical statement holds for the unchanged six-edge core. All strict chamber comparisons (213.3) hold throughout. At $b=b_*$ the limiting value is exactly zero, including closed comparisons. No numerical error constants from §214's larger box are asserted here. For represented $K$-inputs, $b=\beta_0+\beta_1\sqrt2$ gives the terminating exact output and threshold test

$$
(V_0,V_1)=\left(\frac{\beta_0}3-\frac6{23},\frac{\beta_1}3\right),\qquad
V_-\le z\ \Longleftrightarrow\ 23b-18\le69z\quad(z\in K).
\tag{215.3}
$$

Proof. The [frozen left certificate](../../../replay/q61-left-contact/input-affine_certificate.json) lists 42 rational affine columns, including zero, and 168 distinct (column, critical label) records. For each record ONE dominator $D_e(j)$ works for ALL three incoming Bob indices p. Its actual two-edge paths $p\to k\to l$ satisfy

$$
M_e(p,k)+R(k,l)+c_j(l)\le\lambda_-+c_{D_e(j)}(p),\qquad
\lambda_-=-12/23+2b/3\le0.
\tag{215.4}
$$

The independent literal verifier checks all 504 inequalities over the ENTIRE slab: 376 have strictly positive minima and 128 are affine identities. For an affine slack $f=f_0+f_tt+f_rr+f_bb+f_vv$, its exact minimum is

$$
f(t_0,r_0,b_0,v_0)+f_b(b_{\rm ext}-b_0)-\varepsilon(|f_t|+|f_r|+|f_v|),
\tag{215.5}
$$

where $b_{\rm ext}=b_*-2/100000$ if $f_b\ge0$, otherwise $b_*$. This is minimization over four independent coordinates, not sampling. Every comparison uses exact rational arithmetic and squared rational comparisons in the positive embedding of $K$; strict $0<t,b<1$ separately justify the literal matrix branches.

For $\Phi(S)=\max_j\min_p(S_p+c_j(p))$, the zero column and compact bounded columns give $\min S\le\Phi(S)\le\min S+C$, including singular prescribed-start rows. The actual pair minimum is at most each exhibited path. Associativity with the SAME incoming Bob index therefore gives $\Phi(T_{eR}S)\le\lambda_-+\Phi(S)$ for EVERY row with finite minimum and EVERY critical label. This proves a whole-word upper bound; no restriction to discovery words or forward-reachable rows, coordinate-dependent dominators, or reset at a pair boundary is used.

The physical reductions retain duration: each preparation $U$ has entries $\le-7$, so $U\le L$ and $UR\le LL$; replacing preparations raises Bob's row and is legal with Alice's terminal free. This proves equality of original/core optimized scores at each horizon under the target free-terminal conventions. All 27 competing paths certify $L\le M_{X_-}R$ (an expensive exhibited path alone would not lower-bound a minimum). Replace q loops by these pairs, keep an actual initial R when starting at B, and complete a final critical edge by R. Each row minimum of R is zero, so completion preserves the true free-Bob-terminal score. The new length is $2m=n-\delta+q+\eta\ge n-1$, where $\delta,\eta\in\{0,1\}$. Since $\lambda_-\le0$, the pair bound gives $H_n\le n\lambda_-/2+O(1)$ with one global bounded error, even for arbitrarily many loops and at the contact.

For the lower bound take the native 23-pair word

$$
Q=[Y_+][Y_-]^3[Y_+][Y_-]^4[Y_+][Y_-]^3[Y_+][Y_-]^4[Y_+][Y_-]^4,
\qquad E_-=(0,1,0),
\tag{215.6}
$$

where EVERY bracket is its literal critical edge FOLLOWED by R. It has 46 physical edges and signed spelling `+---+----+---+----+----`. The verifier retains all predecessor/intermediate choices in the actual min-plus product and proves the affine coefficient identity

$$
T_Q(E_-)=E_-+23\lambda_-\mathbf1.
\tag{215.7}
$$

Of 621 competitor inequalities, 499 have strictly positive whole-slab minima, 118 are identities, and FOUR nonidentity slacks vanish on the closed contact face. Actual L from A or RL from B sends every prescribed/free Bob start to $-\mathbf1$. The sandwich $E_--2\mathbf1\le-\mathbf1\le E_--\mathbf1$ propagates through repeated Q by monotonicity and common-additive equivariance. At most 45 remaining physical edges have uniformly bounded costs ($|P|\le12$ is checked for all 99 entries), yielding $H_n\ge n\lambda_-/2-O(1)$ at EVERY horizon. The comparison eigenrow need not be physically prepared. This establishes the limit directly and proves (215.2). Exact field arithmetic decides domain membership and (215.3), including equality; the real-parameter identity is not an algorithm for arbitrary exact-real representations. $\square$

### 215.2. Same cyclic Alice word, exact contact and Bob endpoint diagnosis

**Proposition 215.2 (Two-sided contact of the original optimized value).** On $\mathcal E_-\cup\mathcal E_+$, the same cyclic Alice word (215.6), with its actual entry and bounded suffix, attains the optimized asymptotic value

$$
V(b)=\min\left(\frac b3-\frac6{23},\frac3{23}-\frac b6\right).
\tag{215.8}
$$

For each fixed allowed $(t,r,v)$, V is continuous at $b_*$, negative on either side, zero at contact, and has exact left derivative $1/3$ and right derivative $-1/6$. These are derivatives in b of the actual optimized game. Bob has actual constant-state closed 46-edge responses attaining its minimum cycle mean: state 2 on the left, states 0 or 1 on the right, tied at contact. No uniqueness of responses or finite-horizon optimality of period prefixes is asserted.

Proof. Theorem 215.1 and accepted Theorem 214.1 give the two values. The independent replay also rechecks the ENTIRE right slab, with its 33-column certificate, 396 upper path inequalities and 621 lower competitors. The accepted right spelling `---+----+---+----+---+-` is exactly (215.6) rotated by 15 PAIRS, or 30 physical edges. More strongly, in the SAME phase as (215.6), the full $3\times3$ min-plus product on the union is

$$
\begin{gathered}
h=6-23b/3,\quad l=-12+46b/3,\quad g=-2+4b/3-v,\quad m=\min(h,l),\\
Q=\begin{pmatrix}h&h+1&g+1\\g&h&g\\m&m+1&l\end{pmatrix}.
\end{gathered}
\tag{215.9}
$$

Each side is independently reconstructed from every singular Bob start, retaining all endpoints and checking 1809 competitors per slab plus the literal retained paths. In particular $Q_{00}=Q_{11}=h$ and $Q_{22}=l$ are the same affine formulas on both sides, although $Q_{20},Q_{21}$ change branch. Four slacks $18-23b$ in the left-selected transcript become negative to the right. Extrapolating that transcript would be invalid; the separate right reconstruction supplies (215.9).

The diagonals are exact ONE-period minima with BOTH Bob endpoints equal to the indicated vertex. Staying at 0 or 1 on every physical edge costs $5(-b/3)+18(1-b)/3=h$; staying at 2 costs $5(2b/3)-18(2(1-b)/3)=l$, and $R_{jj}=0$. A diagonal alone would not determine the free-endpoint repeated-period game: mixed-period responses matter. All eight simple cycles in the full-period graph are checked, namely $(0),(1),(2),(0,1),(0,2),(1,2),(0,1,2),(0,2,1)$. Their means are $\ge m$, and a diagonal attains m. Indeed $h,l\ge m$, $m\le0$ and $g+1>0$; the five mixed-cycle totals are $h+1+g$, $g+1+m$, $g+m+1$, $h+1+g+m$ and $2g+m+2$, each at least its cycle length times m. Thus the exact minimum cycle mean is m and the physical rate is $m/46=V$.

The same-phase eigenrows $E_-=(0,1,0)$ on the left and $E_+=(0,1,9b-7-v)$ on the right satisfy $E_\pm Q=E_\pm+m\mathbf1$ and remain in $[0,1]^3$ on their respective closed slabs. The replay checks all nine competitors for each identity; actual L/RL entry gives all starts as above. This proves attainment by the same physical cyclic Alice word without assigning a fictitious Bob boundary state. Formula (215.8) now gives the value and derivatives. $\square$

**Corollary 215.3 (Independent terminal constraints change only bounded error).** On these two slabs, independently prescribing or freeing either player's terminal gives the SAME asymptotic value for all independent prescribed/free starts, at feasible horizons (in particular every sufficiently large horizon).

Proof. For every nonempty word and every singular or finite starting Bob row, each fixed Bob terminal j has $F_{\rm free}(w;S)\le F_j(w;S)\le F_{\rm free}(w;S)+3$. Use a minimizing predecessor of the last edge and change ONLY its final destination; all 297 last-edge column-spread inequalities are checked for the eleven literal edge types. For Alice terminal A, use actual L or RL entry of length p=1 or 2 followed by $Q^kL^h$, with $n=p+46k+h$ and $0\le h\le45$. For terminal B, instead use $n=p+46k+h+1$ and append one actual $Y_+$ edge. These bounded suffixes and the eigenrow sandwich give $nV-O(1)$, while restricting Alice's terminal cannot raise her free-terminal upper bound; fixing Bob's endpoint adds at most 3. No claim concerns impossible small horizons such as B-to-B in one edge. $\square$

### 215.3. Provenance, exact replay and remaining scope

The Codex research author supplied the left slab and certificate; their [proof bytes](../../../replay/q61-left-contact/input-proof.txt), SHA-256 `7db82a585830ae4f139f899b33b65d83998d66d3b411347c783a262cb8253b90`, are preserved verbatim with the frozen candidate inputs. The separate [independent audit](../../../replay/q61-left-contact/independent-audit.txt) supplies the all-endpoint reconstruction, cycle-mean and fixed-terminal clarification. It adapts the accepted independent verifier, embeds the literal matrices, and executes/imports no author discovery, verifier or probe. This is context-informed independent checking, not blind or model-diverse consensus; no additional Pro/CLI review seat is claimed. The publication owner checks frozen hashes, replay equality and the stated scope. Meyerovitch and Young retain authorship of the original question; §§213–214 and their contributors retain their prior constructions and results. Source licenses remain unchanged; repository additions use Apache-2.0. The [provenance](../../../replay/q61-left-contact/provenance.json) and [frozen-input manifest](../../../replay/q61-left-contact/input-manifest.json) record exact versions and hashes, including the independently read arXiv v1 TeX; no global priority or later-version claim is made.

Run ordinary Python with assertions enabled, from any location:

```sh
python3 -B replay/q61-left-contact/independent_verify.py
```

The path above is relative to the repository root; the program itself finds its two adjacent frozen certificate JSON files without relying on the current directory. It uses only the standard library, writes JSON to stdout, and imports no author code. The [observed independent result](../../../replay/q61-left-contact/independent-result.json) records exact whole-slab margins, selected paths, propagated rows, all endpoints, eight cycle means and the four failed cross-contact transcript comparisons. This finite arithmetic evidence supports the proofs above; it is not Lean/kernel verification or freezing.

The precise new advance is the formerly uncertified left slab and its negative-to-zero-to-negative contact, with one common actual Alice cycle and competing actual Bob responses in the ORIGINAL optimized game. §214's dense same-clock chart obstruction at its zero-face fixture remains compatible with this value; that inherited all-k obstruction is not independently re-proved by this finite replay. The formalization targets are Theorem 215.1, Proposition 215.2 and Corollary 215.3 with exactly their displayed domains, physical clocks, offline quantifiers, starts, terminals and equality cases. They remain ordinary proof candidates. The rest of the two-below chamber, arbitrary primitive graph pairs, arbitrary $K$-payoffs, a terminating exact algorithm on ALL Q6.1 inputs and universal field membership remain outstanding. Periodic asymptotic attainment and actual closed Bob responses do not prove soficity or membership in the specific $Y^\dagger_{(H,G)}$ shift and do not resolve Q6.2.

## 追加锚（本行以下为增补区）

## 216. The literal eleven-edge game's all-toll natural diagonal-cap comparison

This append extends the cap comparison of the literal §§213–215 game to $0<t,b<1$ and all finite real tolls $r,v$. There is still exactly ONE angle per orientation: both $X$ signs use $t$, both $Y$ signs use $b$. All eleven physical Alice edges, all 99 Bob costs and duration-one clocks are retained. Zero and negative tolls extend the same displayed payoff formulas; they are not points of the strict positive chamber (213.3). No previous manuscript statement or byte is revised. The preceding small slabs keep their stated domains.

The external game and Question 6.1 are due to Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1), equation (6) and §6. Alice first chooses her WHOLE legal walk; Bob then minimizes over his WHOLE responding walk. This section proves a comparison with the designated diagonal cap, not a formula for a negative optimized value or a decision at an independently supplied negative threshold. Its independently approved [exact author proof](../../../replay/q61-natural-cap/proof.txt) and [audit](../../../replay/q61-natural-cap/audit.txt) remain available verbatim.

**Theorem 216.1 (All finite real tolls, closed natural diagonal cap).** In exactly the physical game specified below, for $0<t,b<1$ and finite real $r,v$, the optimized limiting value exists and is the same for all twelve independent prescribed/free choices of Alice's and Bob's starts, with both ends free. Define

$$
\rho(\theta)=\begin{cases}1/q,&\theta=p/q\text{ rational in lowest terms},\\0,&\theta\text{ irrational}.\end{cases}
$$

Then

$$
V\le0,\qquad V=0\ \Longleftrightarrow\ V\ge0\ \Longleftrightarrow\ r\le\rho(t)\ \text{or}\ v\le\rho(b).
\tag{216.1}
$$

If both reverse inequalities are strict, the finite scalar-cover certificate in the proof gives $V\le-a/(3T)<0$. For represented $\mathbb Q(\sqrt2)$ inputs its $a$, integer $T$ and positive gap are exactly computable. The statement over real parameters does not posit an algorithm for arbitrary exact-real representations.

Proof. In local coordinates $(0,\mathrm{active},\mathrm{parked})$, for angle $\theta$, toll $u$ and $\delta\in\{\theta,\theta-1\}$, put

$$
\begin{gathered}
A_\delta=\max(0,-\delta),\quad B_\delta=\min(1,1-\delta),\\
C_u(\delta)=\begin{pmatrix}0&B_\delta&1\\-A_\delta&0&1\\0&-u&0\end{pmatrix},\qquad
d(\delta)=\tfrac13(-\delta,2\delta,-\delta),\\
M_u(\delta)_{ij}=C_u(\delta)_{ij}+d(\delta)_j,\qquad
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
\end{gathered}
\tag{216.2}
$$

$X$ uses $(\theta,u)=(t,r)$; $Y$ uses $(b,v)$ and interchanges indices 1 and 2 in BOTH rows and columns, including the column shift $d$. There are four critical Alice edges $X_+,X_-,Y_+,Y_-$ from A to B, compulsory $R$ from B to A, and loop $L$ from A to A. The other five A-to-B edges are preparations: four are (216.2) with $-u$ replaced by 1 and then 10 subtracted from EVERY entry, and the fifth is $R-10$. Every one of the eleven edges has duration one. Alice's adjacency is $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$ with positive square; Bob has all nine ordered edges including loops, hence positive adjacency. Both graphs are primitive at every parameter considered.

For an incoming score row $S$ define

$$
(T_eS)_j=\min_i(S_i+M_e(i,j)),\qquad F(w;S)=\min_j(T_wS)_j.
\tag{216.3}
$$

This is the exact whole-response recurrence, retaining every intermediate Bob endpoint; $R$ never restarts Bob. A free start is $(0,0,0)$, and a prescribed Bob start has one zero and two infinities. Every first physical edge makes that row finite. Write $m(S)$ for the mean of a finite row. The three diagonal candidates, whether or not they win, show $m(T_eS)\le m(S)$ on critical edges and $R$, since their diagonal sums are zero. Each preparation decreases the mean by at least 10, and $L$ by at least 1. Thus $F(w;0)\le m(T_w0)\le0$ at EVERY horizon. A prescribed Bob start gives only a bounded initial error after its first edge.

The value limit can also be justified directly. Let $a_n$ be the maximal free-start score of legal length-$n$ Alice words. Monotonicity and common-additive equivariance give $F(uw;0)\ge F(u;0)+F(w;0)$ for concatenable words. Primitivity supplies a common connector length $k$ for every ordered Alice vertex pair. At a fixed input let $C$ bound absolute physical costs. Repeat an optimal length-$n$ word with these connectors and pad to later horizons: the connector costs at worst $kC$ per copy, so

$$
\liminf_{m\to\infty}a_m/m\ge(a_n-kC)/(n+k).
$$

Taking $n$ along an upper-limit subsequence proves existence. The same bounded connectors handle prescribed Alice starts; after one edge each singular Bob row is finite and differs from the free-start row by bounded coordinatewise constants. These bounds prove independence of all twelve starts. Both terminals throughout are free.

For any nonempty singular or finite row, the literal return has the form

$$
T_RS=s\mathbf1+(0,x,y),\quad s=\min S,\quad 0\le x,y\le1.
\tag{216.4}
$$

Its first column minimum is $s$ and the others are between $s$ and $s+1$. Also $T_LS=(\min S-1)\mathbf1$. At a square row $s\mathbf1+(0,x,y)$ in the selected local coordinates, equality of critical input and output means holds precisely when all three diagonal candidates win. Substitution gives the CLOSED guards

$$
0\le x,y\le1,\qquad x\le y-u,\qquad A_\delta\le x\le B_\delta.
\tag{216.5}
$$

Indeed column 0 requires $x\ge A_\delta,y\ge0$; the active column requires $x\le B_\delta,x\le y-u$; the parked column requires $y\le1,y-x\le1$, the latter redundant on the square. On these guards the raw update has projective coordinates $(x+\delta,y)$ and the actual column shift $d(\delta)$. It is again a square row fixed by $R$. A critical-return pair has zero mean loss precisely here, since its two nonnegative losses must separately vanish. At $x=1-\theta$ both signs are permitted: their physical outputs 1 and 0 are distinct. No identification of physical endpoints on a circle is made.

For sufficiency select an axis with angle $\theta$ and toll $u\le\rho(\theta)$. Let $E$ have coordinate 0 equal to zero, selected active coordinate zero and parked coordinate one. Starting at $z_0=0$, set $z_n=\{n\theta\}$, using plus when $z_n<1-\theta$ and minus otherwise, and put an actual $R$ after every sign. For reduced rational $p/q$ the phases are $0,1/q,\ldots,(q-1)/q$ in rotation order, so $z_n\le1-1/q\le1-u$, INCLUDING $u=1/q$. For irrational $\theta$ the assumption is $u\le0$, and $z_n<1\le1-u$. Thus all guards hold and all returns are tight. The actual unnormalized virtual row at every pair boundary, and just before $R$, is

$$
(-z_n/3,\ 2z_n/3,\ 1-z_n/3)
\tag{216.6}
$$

in local coordinates. Its mean is $1/3$ and its minimum is at least $-1/3$. In the rational case the $q$-pair, $2q$-physical-edge product fixes $E$ exactly, with zero accumulated raw shift. The irrational word is explicitly specified and need not be periodic.

$E$ need not be physically prepared. The actual prefix $L$ from A, or $RL$ from B, sends EVERY allowed Bob start to $-\mathbf1$. The sandwich $E-2\mathbf1\le-\mathbf1\le E-\mathbf1$ propagates by (216.3) through every physical prefix, giving a lower score at least $-7/3$ after entry, including unmatched final critical edges. Initial prefix horizons are bounded as well. The mean upper cap now gives $V=0$. This chooses Alice's complete word without observing Bob or prescribing any intermediate endpoint.

For necessity assume $r>\rho(t)$ and $v>\rho(b)$. Choose

$$
0<a\le1/12,\qquad6a\le r-\rho(t),\qquad6a\le v-\rho(b).
\tag{216.7}
$$

For each axis $i$ write $(\theta_i,u_i)=(t,r)$ or $(b,v)$ and $g_i=u_i-3a>\rho(\theta_i)$. Choose an integer $H_i\ge1$ whose distinct phases $\{j\theta_i\}$, $0\le j<H_i$, have largest circular gap STRICTLY smaller than $g_i$. For rational $p/q$, $H_i=q$ works. For $g_i>1$, $H_i=1$ works with gap one. For an irrational angle, density of its forward orbit supplies finite segments with arbitrarily small maximum gap. For completeness the usual pigeonhole construction gives a nonzero rotation step arbitrarily close to zero; its forward or backward multiples give arbitrarily fine circle nets, and negative iterates are limits of positive iterates. A sufficiently long forward segment therefore contains the required net. Enumeration of finite segments terminates. The strict gap excludes $H_i$ consecutive rotated phases from EVERY closed real interval of length $1-g_i$: for $0<g_i\le1$ its open circular complement would force a gap at least $g_i$; if $g_i>1$ the interval is empty. Translations and closed contacts are included.

Set the real parameter $u_{\min}=\min(r,v)$ and the integers

$$
\begin{gathered}
R_{\max}=1+\left\lfloor\frac{1+2a}{u_{\min}-a}\right\rfloor,\qquad
B=R_{\max}(\max(H_X,H_Y)-1),\\N=B+1,\qquad T=2N+2.
\end{gathered}
\tag{216.8}
$$

The denominator is positive. We claim every $N$-pair critical-return word from EVERY real square seed loses more than $a/3$ in mean. Suppose otherwise. For each physical critical or return edge with diagonal shift $d$, define its nonnegative column deficits $D_j=S_j+d_j-(T_eS)_j$. Their sum is three times that edge's mean loss. Accumulate the pre-edge deficits as $E_k$ and set $Z_k=S_k+E_k$. Then

$$
Z_{k+1}=Z_k+d_k,\qquad E_k\ge0,\qquad\sum_jE_{k,j}\le a.
\tag{216.9}
$$

For an off-diagonal $C_{ij}$ the actual column minimum gives $S_j-S_i\le C_{ij}+D_j$. Consequently

$$
Z_j-Z_i\le C_{ij}+D_j+E_{k,j}-E_{k,i}\le C_{ij}+a.
\tag{216.10}
$$

The last step uses $D_j+E_{k,j}\le\sum_l(E_{k,l}+D_l)\le a$ and $E_{k,i}\ge0$. There is ONE total deficit budget over all columns and times, not a new error $a$ at each step. In local projective coordinates $(x,y)$ of $Z$, every critical input satisfies

$$
-a\le x,y\le1+a,\qquad x\le y-u_i+a,\qquad A_\delta-a\le x\le B_\delta+a.
\tag{216.11}
$$

After $x\mapsto x+\delta$ the coordinates remain in this expanded square. Since $u_i>a$, the active input is strictly below the parked coordinate. Each move preserves that parked maximum, hence never decreases $\max(x,y)$. At an orientation switch the next active input is the old parked maximum; the next parked coordinate must exceed it by at least $u_{\mathrm{next}}-a$. Thus the preceding move increased the maximum by at least $u_{\min}-a$. Distinct switches charge distinct preceding moves. The maximum stays in $[-a,1+a]$, so there are at most $\lfloor(1+2a)/(u_{\min}-a)\rfloor$ switches and $R_{\max}$ constant-axis runs. This uses a bounded monotone maximum, without assuming finitely many reachable rows.

Within a run the parked coordinate stays fixed, the active phases rotate by $\theta_i$ modulo one regardless of chosen signs, and (216.11) puts every active input in

$$
J_i=[-a,1-u_i+2a],\qquad |J_i|=1-u_i+3a=1-g_i.
$$

The strict cover bound permits at most $H_i-1$ moves per run. Thus there are at most $B$ pairs, contradicting $N=B+1$. This is a universal argument over all real seeds and all controls, including all tied predecessors, rather than finite sampling.

Now take ANY physical word of length $T$ and any finite incoming row. If it contains a loop or preparation, that edge alone loses at least 1 or 10, greater than $a/3$, while all other losses are nonnegative. Otherwise it alternates critical edges and $R$. From A discard the first pair; from B discard the first $R$. Equation (216.4) supplies a square seed and at least $N$ full pairs remain within $T=2N+2$ edges. Extra edges have nonnegative loss. Every length-$T$ physical block therefore loses more than $a/3$. For free Bob start,

$$
F(w;0)\le m(T_w0)\le-\lfloor |w|/T\rfloor a/3,\qquad V\le-\frac a{3T}<0.
\tag{216.12}
$$

For prescribed Bob start process the first edge, obtaining a finite row with bounded initial mean, then use the same blocks. All Alice starts were included. This proves the strict reverse case and completes (216.1). $\square$

**Proposition 216.2 (Terminating exact field decision and uniformly moved cap).** At represented $\mathbb Q(\sqrt2)$ inputs, the closed comparison in (216.1) has a terminating exact algorithm. On the positive branch it outputs exact $V=0$ and the specified attaining word; on the negative branch it outputs the finite certificate (216.7)–(216.12), an upper bound rather than an asserted exact value. Adding a represented $\tau$ to EVERY physical cost moves the value to $V+\tau$ and decides the closed comparison with that moved cap $\tau$.

Proof. For $\theta=A+B\sqrt2$, rationality is exactly $B=0$; use the reduced denominator of $A$ to compute $\rho$, or zero when $B\ne0$. Exact signs of $A+B\sqrt2$ use rational comparisons and, when the terms have opposite signs, comparison of $A^2$ with $2B^2$. Thus equality is retained. Test $r\le\rho(t)$ and $v\le\rho(b)$. On failure take $a=\min(1/12,(r-\rho(t))/6,(v-\rho(b))/6)$. Integer doubling and bisection compute exact floors, and sorting finitely many exact phases verifies every circular gap. The proof of Theorem 216.1 guarantees that cover enumeration terminates. No polynomial period-length bound is asserted. Each length-$n$ responding walk gains exactly $n\tau$ after a uniform shift of ALL 99 entries, including $R,L$ and all preparations, so the optimized value gains $\tau$ and the negative certificate becomes $V_{\rm shifted}\le\tau-a/(3T)$. $\square$

An independently supplied negative threshold $z$ for the UNSHIFTED game is a different problem. Subtracting $z$ from all entries also moves the designated cap to $-z$; the proposition still compares with the moved cap, not with an arbitrary new zero level. Neither an arbitrary-negative-threshold decision, an exact negative value nor universal field membership follows.

**Corollary 216.3 (Native rational toll contact and strict same-word separation).** Fix $t=1/4+2\sqrt2/15$, $r=1/5$, $b=18/23$. On the entire finite real $v$ line, $V=0$ exactly for $v\le1/23$ and $V<0$ for $v>1/23$. The points $v=1/25,1/23,1/20$ all satisfy the strict original chamber (213.3). At $v=1/20$,

$$
-\frac3{21160}\le V\le-\frac1{2561280}<0.
\tag{216.13}
$$

The same cyclic 23-pair word of §215 attains zero at contact; beyond contact its actual whole-Bob rate is negative even though all three constant-state responses cost zero.

Proof. $t$ is irrational and $r>0$, whereas $b$ has reduced denominator 23; apply Theorem 216.1. Exact field signs in the replay verify EVERY chamber inequality, including those involving $d=t-r,e=b-v,c=3b-2,h=1-d-e,W=c+h$ and $\ell=1/3$, at the three stated points. At $v=1/23$ the rotation word is `+---+----+---+----+----`, each sign a literal $Y$ edge followed by $R$, hence 46 physical edges. Its product fixes $E=(0,1,0)$; the actual $L/RL$ sandwich proves free-endpoint attainment. At $v=1/20$ the full all-endpoint product is

$$
Q=\frac1{460}\begin{pmatrix}-3&457&-3\\-463&-3&-463\\-3&457&-3\end{pmatrix}.
\tag{216.14}
$$

All eight simple cycle means are $-3/460$ and $T_QE=E-(3/460)\mathbf1$. Actual entry and bounded intermediate prefixes give rate $-3/21160$, a lower witness for the optimized value. The replay also records a 46-edge Bob response from 0 back to 0 with cost $-3/460$, independently resummed by the audit checker. It changes Bob states INSIDE the period. Constant-state paths cost zero; the negative diagonal product entries already minimize over internal responding paths and are not constant-state costs.

For the all-word upper bound take $a=1/920$, $g_X=181/920$, $g_Y=43/920$. Seven $X$ phases have largest gap $5t-2=-3/4+2\sqrt2/3<181/920$; the 23 $Y$ phases have gap $1/23=40/920<43/920$. Thus $R_{\max}=1+\lfloor922/45\rfloor=21$, $N=21(23-1)+1=463$, $T=928$, and $a/(3T)=1/2561280$. This upper bound holds for ALL physical Alice words, including mixed orientations, preparations and loops; it is not inferred from the selected negative period. Neither endpoint of (216.13) is asserted to be the exact optimized value. $\square$

For a fixed irrational $t$ and positive $r$, the complete positive-toll zero set is therefore $b=p/q$ reduced, $0<p<q$, $0<v\le1/q$. At fixed positive $v$ this leaves finitely many rational $b$ with $q\le1/v$. This is a direct cap consumer beyond the small boxes of §§214–215. It gives no formula on their negative complement.

### 216.1. Assignment-cap qualification, provenance, replay and remaining scope

The term “natural diagonal cap” here means the upper bound from the DESIGNATED diagonal candidates in (216.2). It need not equal the minimized-permutation assignment cycle cap of Theorem 2.2 for all tolls. The audit's [exact assignment clarification](../../../replay/q61-natural-cap/assignment-cap-clarification.json) takes $t=b=1/2$, $r=v=3$: critical assignment weights on each orientation are $-2/3,-5/6$, $R$ has weight zero, $L$ weight $-1$, and preparations weight at most $-10$. Their maximum assignment cycle mean is $-1/3$, while the designated diagonal cap is zero. No optimal-assignment equality is used by Theorem 216.1.

The [author provenance](../../../replay/q61-natural-cap/provenance.json), [literature receipt](../../../replay/q61-natural-cap/literature-receipt.json), [source context](../../../replay/q61-natural-cap/source-context.txt) and [publication manifest](../../../replay/q61-natural-cap/publication-manifest.json) preserve the approved source evidence. Research and independent audit read immutable Theory `18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5`; publication appends on current dev without changing those historic reads. Frozen hashes include the base volume, Continuations IV/V and the arXiv v1 HTML. The recorded live abstract showed only v1, submitted 22 March 2026; its HTML matched the pinned snapshot. That version check is not a comprehensive priority search or a claim about future literature. Meyerovitch and Young retain attribution for the original game/question. Existing source licenses remain unchanged; repository additions follow Apache-2.0.

The Codex research worker assigned `q61-unrestricted` supplied the proof and author replay. The separate context-informed audit read those materials, checked the pinned source and live arXiv, and wrote its own field arithmetic, expanded physical matrices and endpoint recurrence WITHOUT importing author code. Its [APPROVE audit](../../../replay/q61-natural-cap/audit.txt), [independent checker](../../../replay/q61-natural-cap/independent_check.py) and [observed result](../../../replay/q61-natural-cap/independent-result.json) are preserved. Publication renders that approved proof and includes the audit's assignment qualification; it adds no further review or model-diversity claim. No Pro seat, Lean build, kernel acceptance, freezing or external priority is claimed.

The source-derived mechanisms are credited to Theorem 2.2 (column deficits and physical-start comparison), Theorem 27.1 (closed rational/irrational rotation widths), Theorem 203.1 (monotone maximum, bounded switches and strict subcap under its narrower hypotheses), §§206/208 (all-toll maps and starts), and §§213–215 (both-index $Y$, strict native chamber and optimized local slabs). The extension here removes the irrational/below-angle and small-neighborhood restrictions for THIS cap comparison and supplies a two-scalar-cover near-tight certificate and native toll-contact separation. The elementary rotation-width mechanism is not claimed as new external work.

Run with assertions enabled from any current directory, using the checkout's paths:

```sh
python3 -B replay/q61-natural-cap/replay.py
python3 -B replay/q61-natural-cap/independent_check.py
```

Both programs are standard-library only, write JSON to stdout and require no adjacent mutable research files. Their observed outputs are frozen as `replay-output.json` and `independent-result.json`; the publication receipt checks exact reproduction from an unrelated directory. The author replay checks 900 integral-grid cases (756 zero-cycle, 144 negative), exact covers and every full-period endpoint. The independent checker verifies 1,000 guard cases, closed wrap/coupling contacts, eight entry combinations, irrational nonpositive-toll prefixes, equal angles, reduced rational denominators, high tolls, all 99 physical costs and uniform shifts. It also checks nearby rational contacts and reconstructs (216.14). These finite computations support the universal real-seed proof, rather than replace it.

Main-repository [Lean PR #43281](https://github.com/the-omega-institute/trureturing/pull/43281), merged at `338f2bbc502a672036225eb6ee3ff513f7b68b87`, is linked ONLY for its §213 same-clock family of distinct reachable residuals. It does not verify this all-toll theorem, its exact negative value, arbitrary thresholds, or the original Q6.1 algorithm. No coverage entry is created from that link. The present cap certificate does not assert a finite forward-state space or a quotient preserving every word score; the same-clock witness remains compatible with it.

Formalization targets are Theorem 216.1, Proposition 216.2 and Corollary 216.3 with exactly their hypotheses, closed equalities, whole offline Bob, all starts and free ends. They remain ordinary mathematical candidates. Arbitrary negative thresholds and negative optimized values in this family, arbitrary primitive graph pairs with arbitrary $\mathbb Q(\sqrt2)$ payoffs, a terminating exact algorithm on ALL original Q6.1 inputs and universal field membership remain outstanding. The specific $Y^\dagger_{(H,G)}$ shift, its soficity and Q6.2 are untouched. Active negative-threshold research is not part of this publication.

## 追加锚（本行以下为增补区）

## 217. Exact negative values on two closed domains of the literal eleven-edge game

This append follows immutable Theory `e0db3410cc04388b8cc6a4e60d441ad438227eac`, including accepted §216 at `88a0f6fefcc0336b510499074308610a5435762b`. It determines exact negative optimized values on two further closed domains of the SAME physical game. The first domain lies inside the strict native rotation chamber (213.3); the second lies outside that chamber while retaining every literal payoff formula and graph edge. Earlier statements retain their original domains and bytes.

The original offline game and question are due to Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1), submitted 22 March 2026, CC BY 4.0: equation (6) maximizes Alice's WHOLE legal walk before minimizing Bob's WHOLE responding walk. Question 6.1 asks for a terminating exact algorithm and field membership for ARBITRARY primitive graph pairs and $\mathbb Q(\sqrt2)$ payoffs. Only the two domains below are resolved here. The supplied [research proof](../../../replay/q61-exact-negatives/q61-negative-threshold/proof.txt) and separate [APPROVE audit](../../../replay/q61-exact-negatives/q61-negative-audit/audit.txt) are preserved verbatim.

The inherited universal affine-column method is (214.9)–(214.15) and (215.4)–(215.5); the physical 23-pair word is (215.6), also (214.16) in the same cyclic phase. The older slabs (214.4) and (215.1) have $v$ near $1/25$, whereas our first slab starts at $99/2000>1/25+1/16000$, with exact separation $151/16000$. Their formulas depending only on $b$ cannot be extrapolated to this new toll range. Corollary 216.3 already supplies the strict-negative bracket (216.13), the full endpoint product (216.14), its mixed-state Bob response and the same word's lower rate. The new universal upper certificate below makes that previously known LOWER endpoint exact; the old finite product is not claimed as a new result.

### 217.1. Literal matrices, domains and all-horizon optimized bounds

Write $s=\sqrt2>0$, $K=\mathbb Q(s)$ in its positive real embedding, $t_c=1/4+2s/15$, and $r_c=1/5$. Retain exactly four critical Alice edges $X_+,X_-,Y_+,Y_-:A\to B$, five preparations $A\to B$, the forced return $R:B\to A$, and $L:A\to A$, each of duration one. Bob has all nine directed transitions on $0,1,2$, including loops. In local order $(0,\mathrm{active},\mathrm{parked})$, for angle $\theta$, toll $u$ and $\delta=\theta$ or $\theta-1$, the physical formulas are

$$
\begin{gathered}
C_u(\delta)=\begin{pmatrix}0&\min(1,1-\delta)&1\\-\max(0,-\delta)&0&1\\0&-u&0\end{pmatrix},\qquad
d(\delta)=\tfrac13(-\delta,2\delta,-\delta),\\
M_u(\delta)_{ij}=C_u(\delta)_{ij}+d(\delta)_j,\qquad
R=\begin{pmatrix}0&1&1\\0&0&1\\0&1&0\end{pmatrix},\qquad L_{ij}=-1.
\end{gathered}
\tag{217.1}
$$

Both $X$ signs use $(\theta,u)=(t,r)$ and both $Y$ signs use $(b,v)$. For Y exchange coordinates 1 and 2 in BOTH matrix indices, including the column shift. Four preparations replace $-u$ by 1 before subtracting 10 from EVERY entry and retain the shifts; the fifth is $R-10$. All 99 original payoffs remain. Alice's adjacency is $\left(\begin{smallmatrix}1&9\\1&0\end{smallmatrix}\right)$, whose square is positive; Bob's adjacency is all ones. Thus these are primitive original instances, including outside the auxiliary chamber.

For a conditional score row $S$ with at least one finite entry define

$$
(T_eS)_j=\min_i(S_i+M_e(i,j)),\qquad
F(w;S)=\min_j(T_wS)_j,\qquad
H_n=\max_{w\text{ legal},\ |w|=n}F(w;S_{\mathrm{initial}}).
\tag{217.2}
$$

Free Bob start means the zero row; a prescribed start has zero at that vertex and infinity elsewhere. Independently, Alice starts at A, B or freely. Splitting a WHOLE Bob path at its final edge proves the recurrence, retaining all intermediate Bob endpoints. Both terminal vertices are free throughout this append. The twelve start conventions refer to the independent three Alice and four Bob choices. Alice specifies her entire word before this minimization and does not observe Bob's realized state.

**Theorem 217.1 (Two exact negative domains and every physical horizon).** Define the closed real domains

$$
\begin{aligned}
\mathcal N={}&\{(t,r,b,v): |t-t_c|\le1/10000,\ |r-r_c|\le1/10000,\ b=18/23,\ 99/2000\le v\le21/400\},\\
\mathcal S={}&[199/300,2/3]\times[7/15,19/40]\times[149/200,151/200]\times[33/50,67/100].
\end{aligned}
\tag{217.3}
$$

At EVERY real parameter point of either domain the full optimized game, for ALL twelve start conventions and EVERY integer $n\ge0$, satisfies

$$
nV-3\le H_n\le nV+1,
\qquad
\begin{cases}
V=V_{\mathcal N}=(1/23-v)/46\in[-83/423200,-277/2116000],&\mathcal N,\\
V=V_{\mathcal S}=(t-r-1/3)/6\in[-29/1200,-1/45],&\mathcal S.
\end{cases}
\tag{217.4}
$$

The same horizon optima hold in the six-edge core obtained by omitting the preparations. In particular $H_n/n\to V$ for positive $n$, independently of all stipulated starts. All tolls are positive and strictly below their own angles on both domains. Every one of the 23 strict comparisons in (213.3), with $\ell=1/3$, holds throughout $\mathcal N$. Throughout $\mathcal S$, however, $t-r\le1/5<33/50\le v$, violating that chamber's condition $v<t-r$. The latter is a theorem on the literal graph outside the rotation chart. No claim of exact $H_n=nV$ or period-prefix optimality is made.

Proof. Every $T_e$ is monotone and commutes with common scalar addition. The actual return obeys

$$
\min T_RS=\min S,\qquad
T_RS=(\min S)\mathbf1+(0,x,y),\quad0\le x,y\le1,
\qquad T_LS=(\min S-1)\mathbf1.
\tag{217.5}
$$

The first identity holds even for singular prescribed-start rows; R does not reset Bob. The reset L has its actual scalar cost $-1$.

For each critical edge let $A_e=M_e\otimes R$ be its actual TWO-edge min-plus product. Take a finite list of columns $c_j$ including $c_0=0$. For each $(j,e)$ use ONE dominator $D_e(j)$ for the whole column and, for each incoming index $i$, a legal path $i\to k_i\to l_i$ such that

$$
M_e(i,k_i)+R(k_i,l_i)+c_j(l_i)\le\lambda+c_{D_e(j)}(i).
\tag{217.6}
$$

The minimum over all nine two-edge paths is at most the exhibited cost, so $A_ec_j\le\lambda\mathbf1+c_{D_e(j)}$. No path is required to minimize. Set

$$
\Phi(S)=\max_j\min_i(S_i+c_j(i)).
\tag{217.7}
$$

All column coordinates in the certificates below are at most $1/3$ on their entire domains. The zero column therefore gives $\min S\le\Phi(S)\le\min S+1/3$, also on singular rows. Associating path minima with the SAME incoming index proves

$$
\begin{aligned}
\Phi(T_{eR}S)&=\max_j\min_i(S_i+(A_ec_j)_i)\\
&\le\lambda+\max_j\min_i(S_i+c_{D_e(j)}(i))\le\lambda+\Phi(S).
\end{aligned}
\tag{217.8}
$$

This iterates over EVERY critical-pair word. In particular it bounds Alice's outer maximum, not just a selected period or discovery trajectory. The columns are an upper potential and are not a quotient preserving every native word's exact score.

Here are complete finite algebraic specifications for both certificates. Edge indices are $0=X_+,1=X_-,2=Y_+,3=Y_-$. Every column entry is a rational affine form in $(1,t,r,b,v)$. For a displayed exact seed define $H_e(c)_i$ by choosing the lexicographically first pair $(k_i,l_i)$ minimizing $M_e(i,k)+R(k,l)+c(l)$ AT THAT SEED, and setting

$$
H_e(c)_i=M_e(i,k_i)+R(k_i,l_i)+c(l_i)-\lambda.
\tag{217.9}
$$

Starting at $c_0=0$, an origin $(j,e)$ defines the next column as $H_e(c_j)$. This is a finite definition of affine forms, not an assertion of seed-selected minimizers elsewhere. In each domination row, four integers are $D_0,D_1,D_2,D_3$; each following group lists the three paths for that edge, in incoming-index order $i=0,1,2$. A two-digit entry means $k_i l_i$, with both digits in $\{0,1,2\}$. Each recipe below supplies every origin, dominator and path, with no search or convergence criterion.

```text
NATIVE SLAB (N)
lambda coefficients: 1/529, 0, 0, 0, -1/23
construction seed (t,r,b,v), as rational pairs A+B*sqrt(2):
  [['1/4', '2/15'], ['1/5', '0'], ['18/23', '0'], ['1/20', '0']]
origins: column 0 is zero; subsequent column: (parent,edge)
  1: (0,1)
  2: (0,3)
  3: (1,0)
  4: (1,1)
  5: (1,3)
  6: (2,1)
  7: (2,3)
  8: (3,1)
  9: (6,0)
  10: (7,1)
  11: (7,3)
  12: (8,0)
  13: (9,1)
  14: (11,0)
  15: (11,3)
  16: (12,1)
  17: (15,0)
  18: (15,2)
  19: (16,0)
  20: (18,3)
  21: (19,1)
  22: (20,3)
  23: (22,3)
  24: (23,3)
  25: (24,2)
  26: (25,3)
  27: (26,3)
  28: (27,3)
  29: (28,2)
  30: (29,3)
  31: (30,3)
  32: (31,3)
  33: (32,3)
  34: (33,2)
  35: (34,3)
  36: (35,3)
  37: (36,3)
  38: (37,3)
j | D0 D1 D2 D3 | paths for e=0 / e=1 / e=2 / e=3
 0 | 0 1 0 2 | 00 00 00 / 00 00 10 / 00 00 00 / 00 20 00
 1 | 3 4 0 5 | 00 11 22 / 11 11 11 / 00 11 00 / 00 22 22
 2 | 0 6 0 7 | 00 00 22 / 00 11 11 / 00 11 00 / 00 22 22
 3 | 0 8 0 1 | 00 00 22 / 00 11 11 / 00 11 00 / 00 22 22
 4 | 0 0 0 0 | 02 11 22 / 11 11 11 / 02 11 22 / 22 22 22
 5 | 1 0 0 1 | 01 11 22 / 11 11 11 / 01 11 22 / 22 22 22
 6 | 9 1 0 1 | 02 11 22 / 11 11 11 / 02 11 22 / 22 22 22
 7 | 0 10 0 11 | 00 11 22 / 11 11 11 / 00 11 00 / 00 22 22
 8 | 12 1 0 5 | 00 11 22 / 11 11 11 / 00 11 22 / 22 22 22
 9 | 0 13 0 0 | 00 00 22 / 00 11 11 / 00 11 22 / 22 22 22
10 | 0 0 0 0 | 02 11 22 / 11 11 11 / 02 11 22 / 22 22 22
11 | 14 1 0 15 | 00 11 22 / 11 11 11 / 00 11 00 / 00 22 22
12 | 0 16 0 1 | 00 00 22 / 00 11 11 / 00 11 22 / 22 22 22
13 | 2 0 0 1 | 02 11 22 / 11 11 11 / 02 11 22 / 22 22 22
14 | 0 16 0 1 | 00 00 22 / 00 11 11 / 00 11 00 / 00 22 22
15 | 17 0 18 15 | 00 11 22 / 11 11 11 / 00 11 22 / 22 22 22
16 | 19 1 2 1 | 02 11 22 / 11 11 11 / 02 11 22 / 22 22 22
17 | 0 15 0 1 | 00 11 22 / 11 11 11 / 00 11 22 / 22 22 22
18 | 0 0 0 20 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
19 | 0 21 0 0 | 00 00 22 / 00 11 11 / 00 11 22 / 22 22 22
20 | 0 0 0 22 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
21 | 2 1 0 1 | 02 11 22 / 11 11 11 / 02 11 22 / 22 22 22
22 | 1 0 0 23 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
23 | 1 0 0 24 | 00 11 22 / 11 11 11 / 00 11 00 / 00 22 22
24 | 1 0 25 5 | 01 11 22 / 11 11 11 / 01 11 22 / 22 22 22
25 | 0 0 0 26 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
26 | 0 0 0 27 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
27 | 1 0 0 28 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
28 | 1 0 29 24 | 00 11 22 / 11 11 11 / 00 11 22 / 22 22 22
29 | 0 0 0 30 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
30 | 0 0 0 31 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
31 | 1 0 0 32 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
32 | 1 0 0 33 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
33 | 1 0 34 5 | 00 11 22 / 11 11 11 / 00 11 22 / 22 22 22
34 | 0 0 0 35 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
35 | 0 0 0 36 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
36 | 1 0 0 37 | 00 11 11 / 11 11 11 / 00 11 00 / 00 11 22
37 | 1 0 0 38 | 00 11 22 / 11 11 11 / 00 11 00 / 00 22 22
38 | 1 0 18 5 | 01 11 22 / 11 11 11 / 01 11 22 / 22 22 22

SIX-EDGE BOX (S)
lambda coefficients: -1/9, 1/3, -1/3, 0, 0
construction seed (t,r,b,v), as rational pairs A+B*sqrt(2):
  [['2/3', '0'], ['0', '1/3'], ['3/4', '0'], ['2/3', '0']]
origins: column 0 is zero; subsequent column: (parent,edge)
  1: (0,1)
  2: (0,3)
  3: (1,1)
  4: (1,3)
  5: (2,3)
  6: (3,1)
j | D0 D1 D2 D3 | paths for e=0 / e=1 / e=2 / e=3
 0 | 0 1 0 2 | 00 00 00 / 00 00 10 / 00 00 00 / 00 20 00
 1 | 0 3 0 4 | 00 00 22 / 00 11 11 / 00 22 22 / 22 22 22
 2 | 0 1 0 5 | 00 11 11 / 11 11 11 / 00 11 00 / 00 22 22
 3 | 0 6 0 1 | 02 02 22 / 02 11 11 / 02 22 22 / 22 22 22
 4 | 0 0 0 0 | 01 11 11 / 11 11 11 / 01 11 01 / 01 22 22
 5 | 0 0 0 5 | 01 11 11 / 11 11 11 / 01 11 01 / 01 22 22
 6 | 0 1 0 0 | 02 02 22 / 02 11 11 / 02 22 22 / 22 22 22
```

For an affine slack $f=f_0+f_tt+f_rr+f_bb+f_vv$ on any closed box $\prod_i[L_i,U_i]$, including a degenerate coordinate, its exact minimum is

$$
\min f=f_0+\sum_{i\in\{t,r,b,v\}}f_i\begin{cases}L_i,&f_i\ge0,\\U_i,&f_i<0.\end{cases}
\tag{217.10}
$$

This proves whole-domain inequalities over REAL parameters. Endpoints lie in K; signs of $a+bs$ use rational signs and, for opposite signs, the comparison $a^2$ with $2b^2$, retaining exact zero. Applying (217.10) to every slack of (217.6) gives 468 inequalities on $\mathcal N$, of which 116 have zero minimum and 352 strictly positive minimum, the least positive one being $2s/45-62294/991875$. On $\mathcal S$ there are 84 inequalities, 21 with zero minimum and 63 positive, least $11/900$. Positivity in the first case has the exact certificate

$$
8\cdot991875^2-2025\cdot62294^2=12429692100>0.
\tag{217.11}
$$

Every column is reconstructed by the finite recipe, $c_0=0$, and the exact maximum column coordinate is $1/3$ in each case. Thus (217.8) holds with

$$
\lambda_{\mathcal N}=1/529-v/23=2V_{\mathcal N},\qquad
\lambda_{\mathcal S}=(t-r-1/3)/3=2V_{\mathcal S}.
\tag{217.12}
$$

The [native](../../../replay/q61-exact-negatives/q61-negative-threshold/native-certificate.json) and [six-edge](../../../replay/q61-exact-negatives/q61-negative-threshold/six-edge-certificate.json) static JSON copies expand all columns, every affine slack and every exact minimum. Both supplied programs independently reconstruct (217.1), verify the recipes and the bounds by exact arithmetic, and retain all boundary ties. The auditor additionally enumerates all sixteen endpoint combinations for each affine form, cross-checking coefficient-sign extrema. These are finite identities and box extrema, not sampled physical trajectories extrapolated to infinity. All 23 chamber comparisons are checked throughout $\mathcal N$; positive/below-angle conditions are checked throughout both domains.

Preparations and loops must be treated on the original clock. Every entry of every preparation is at most $-7$ on both boxes (the exact maxima are $-195/23$ on $\mathcal N$ and $-2549/300$ on $\mathcal S$). Hence $U\le L$ and $U\otimes R\le L\otimes L$: the latter upper comparison may use the legal path through the destination index, where $R(j,j)=0$. Replacing each internal preparation-return by LL preserves both length and Alice endpoints while raising every Bob endpoint score. A last unmatched preparation can be replaced by L using Alice's free terminal. Every original word is dominated by a core word at the SAME horizon; reverse word inclusion gives equality of optimized original/core horizon scores.

For the opposite comparison $L\le M_{X_-}\otimes R$, ALL 27 paths are checked:

$$
M_{X_-}(i,k)+R(k,j)\ge-1\quad(0\le i,k,j\le2).
\tag{217.13}
$$

Their least margins above $-1$ are $1799/6000+4s/45$ on $\mathcal N$ and $541/1800$ on $\mathcal S$, both positive. A single expensive path would not establish this lower bound on a minimum.

Now take any length-$n$ core word. From Alice B process and remove its forced initial R, setting $\delta=1$ and retaining the ACTUAL resulting row; otherwise $\delta=0$. Its initial row minimum is zero. Complete a last unmatched critical edge by its literal R if necessary, setting $\eta=1$ or 0; (217.5) preserves the final free-terminal minimum. Replace each of its $q$ loops by $X_-R$. Monotonicity and (217.13) raise the final score, giving $k$ complete critical pairs with $2k=n-\delta+\eta+q$. Since $-1/4<V<0$ on both boxes, (217.8) yields

$$
F(w;S_{\mathrm{initial}})\le k\lambda+1/3
=(n-\delta+\eta+q)V+1/3
\le nV-V+1/3<nV+1.
\tag{217.14}
$$

This is one bounded error for every word, including arbitrarily many loops, singular Bob starts, odd horizons and both Alice starts. For $n=0$, $H_0=0$ directly. Taking the maximum proves the upper half of (217.4). R has never received duration zero, and no common scalar has been discarded.

For a matching lower bound use actual physical Alice periods. On $\mathcal N$ take the inherited word

$$
Q_{\mathcal N}=[Y_+][Y_-]^3[Y_+][Y_-]^4[Y_+][Y_-]^3[Y_+][Y_-]^4[Y_+][Y_-]^4,
\quad E_{\mathcal N}=(0,1,0),\quad D_{\mathcal N}=46,
\tag{217.15}
$$

where EVERY bracket is its critical edge followed by the physical R. Its signed pair spelling is `+---+----+---+----+----`. Throughout the whole slab,

$$
T_{Q_{\mathcal N}}E_{\mathcal N}=E_{\mathcal N}+G_{\mathcal N}\mathbf1,
\qquad G_{\mathcal N}=1/23-v=23\lambda_{\mathcal N}=46V_{\mathcal N}.
\tag{217.16}
$$

For completeness the following is an exact raw physical transcript, specialized only at the fixed $b=18/23$. Each row entry is a pair `(a,u)` meaning $a+uv$; `pred` lists the selected incoming index for output columns $0,1,2$. Step zero is the comparison row. Thereafter steps alternate the indicated signed Y edge with R. Substitution into (217.1) and (217.10) checks that each selected candidate beats ALL three predecessors on the entire slab, including ties. There are $46\cdot3\cdot3=414$ competitor inequalities, 187 with zero minimum. This table retains every raw scalar shift and every Bob column.

```text
step edge pred | row 0; row 1; row 2    (a,u) = a+u*v
 0 start --- | (0,0); (1,0); (0,0)
 1 Y+    002 | (-6/23,0); (17/23,0); (12/23,0)
 2 R     002 | (-6/23,0); (17/23,0); (12/23,0)
 3 Y-    002 | (-13/69,0); (56/69,0); (26/69,0)
 4 R     002 | (-13/69,0); (56/69,0); (26/69,0)
 5 Y-    002 | (-8/69,0); (61/69,0); (16/69,0)
 6 R     002 | (-8/69,0); (61/69,0); (16/69,0)
 7 Y-    002 | (-1/23,0); (22/23,0); (2/23,0)
 8 R     002 | (-1/23,0); (22/23,0); (2/23,0)
 9 Y+    002 | (-7/23,0); (16/23,0); (14/23,0)
10 R     002 | (-7/23,0); (16/23,0); (14/23,0)
11 Y-    002 | (-16/69,0); (53/69,0); (32/69,0)
12 R     002 | (-16/69,0); (53/69,0); (32/69,0)
13 Y-    002 | (-11/69,0); (58/69,0); (22/69,0)
14 R     002 | (-11/69,0); (58/69,0); (22/69,0)
15 Y-    002 | (-2/23,0); (21/23,0); (4/23,0)
16 R     002 | (-2/23,0); (21/23,0); (4/23,0)
17 Y-    002 | (-1/69,0); (68/69,0); (2/69,0)
18 R     002 | (-1/69,0); (68/69,0); (2/69,0)
19 Y+    002 | (-19/69,0); (50/69,0); (38/69,0)
20 R     002 | (-19/69,0); (50/69,0); (38/69,0)
21 Y-    002 | (-14/69,0); (55/69,0); (28/69,0)
22 R     002 | (-14/69,0); (55/69,0); (28/69,0)
23 Y-    002 | (-3/23,0); (20/23,0); (6/23,0)
24 R     002 | (-3/23,0); (20/23,0); (6/23,0)
25 Y-    002 | (-4/69,0); (65/69,0); (8/69,0)
26 R     002 | (-4/69,0); (65/69,0); (8/69,0)
27 Y+    002 | (-22/69,0); (47/69,0); (44/69,0)
28 R     002 | (-22/69,0); (47/69,0); (44/69,0)
29 Y-    001 | (-17/69,0); (52/69,0); (37/69,-1)
30 R     002 | (-17/69,0); (52/69,0); (37/69,-1)
31 Y-    002 | (-4/23,0); (19/23,0); (9/23,-1)
32 R     002 | (-4/23,0); (19/23,0); (9/23,-1)
33 Y-    002 | (-7/69,0); (62/69,0); (17/69,-1)
34 R     002 | (-7/69,0); (62/69,0); (17/69,-1)
35 Y-    002 | (-2/69,0); (67/69,0); (7/69,-1)
36 R     002 | (-2/69,0); (67/69,0); (7/69,-1)
37 Y+    002 | (-20/69,0); (49/69,0); (43/69,-1)
38 R     002 | (-20/69,0); (49/69,0); (43/69,-1)
39 Y-    002 | (-5/23,0); (18/23,0); (11/23,-1)
40 R     002 | (-5/23,0); (18/23,0); (11/23,-1)
41 Y-    002 | (-10/69,0); (59/69,0); (1/3,-1)
42 R     002 | (-10/69,0); (59/69,0); (1/3,-1)
43 Y-    002 | (-5/69,0); (64/69,0); (13/69,-1)
44 R     002 | (-5/69,0); (64/69,0); (13/69,-1)
45 Y-    202 | (1/23,-1); (1,0); (1/23,-1)
46 R     002 | (1/23,-1); (24/23,-1); (1/23,-1)
```

The least raw prefix entry in this transcript, including step zero, is $-22/69>-1$. On $\mathcal S$ use

$$
Q_{\mathcal S}=[X_+][X_-][X_-],\qquad E_{\mathcal S}=(0,0,1),\qquad D_{\mathcal S}=6,\qquad G_{\mathcal S}=t-r-1/3=6V_{\mathcal S}.
\tag{217.17}
$$

Its raw rows, each after the indicated PHYSICAL edge, are

$$
\begin{aligned}
X_+,\ R:\quad&(-t/3,2t/3,1-t/3),\\
X_-,\ R:\quad&(1/3-2t/3,1/3+t/3-r,4/3-2t/3),\\
X_-:\quad&(G_{\mathcal S},G_{\mathcal S},5/3-t),\\
R:\quad&(G_{\mathcal S},G_{\mathcal S},1+G_{\mathcal S}).
\end{aligned}
\tag{217.18}
$$

The three predecessor indices at its six successive edges are `010 / 010 / 020 / 010 / 110 / 010`. Formula (217.10) checks all 54 predecessor competitors over the entire box, including 27 zero minima. The last R clips the third coordinate, and $T_{Q_{\mathcal S}}E_{\mathcal S}=E_{\mathcal S}+G_{\mathcal S}\mathbf1$. The least raw prefix entry is $-2/9>-1$.

Neither comparison row E has to be physically prepared. Actual L from A or RL from B sends EVERY prescribed/free Bob start to $-\mathbf1$, at prefix length $p=1$ or 2 and real cost $-1$. Since $E\in\{0,1\}^3$, one has $E-2\mathbf1\le-\mathbf1\le E-\mathbf1$. Monotonicity and common-additive equivariance propagate this sandwich through repeated Q and EVERY final physical fragment. If $n=p+kD+h$, $0\le h<D$, the specified legal prefix of $LQ^\infty$ or $RLQ^\infty$ has score at least

$$
kG+\min T_{Q[1:h]}E-2\ge kG-3\ge nV-3,
\tag{217.19}
$$

because $G=DV$ and $V<0$. When $n<p$, the available empty word or initial R has score zero. These complete Alice words are fixed before Bob's whole-path choice, with no prescribed Bob boundary endpoint. Taking the outer maximum gives the lower bound of (217.4), including free Alice start. The exact ranges in (217.4) follow by endpoint extrema. Dividing the all-horizon inequalities by $n>0$ proves the asserted limit without an external limit theorem. $\square$

**Proposition 217.2 (Exact represented field output and closed negative thresholds).** For represented $K$ parameters in either domain of Theorem 217.1, domain membership, the exact two rational coefficients of V and comparison with every represented $z\in K$ terminate. Writing $v=v_0+v_1s$, $t=t_0+t_1s$ and $r=r_0+r_1s$ for coefficient representations (not the earlier center notation), the outputs are

$$
\begin{aligned}
\mathcal N:\quad &(V_0,V_1)=((1/23-v_0)/46,-v_1/46),
&V\ge z&\ \Longleftrightarrow\ 1/23-v\ge46z,\\
\mathcal S:\quad &(V_0,V_1)=((t_0-r_0-1/3)/6,(t_1-r_1)/6),
&V\ge z&\ \Longleftrightarrow\ t-r-1/3\ge6z.
\end{aligned}
\tag{217.20}
$$

Reversing BOTH displayed comparison symbols gives the closed tests for $V\le z$. Equality is included, including at negative z and at closed domain boundaries. These are exact negative values and genuine arbitrary represented threshold tests ON THESE TWO DOMAINS; they do not extend the all-toll cap algorithm of Proposition 216.2 to arbitrary negative thresholds elsewhere.

Proof. Rational-pair arithmetic and exact positive-embedding order decide all domain inequalities, (217.20) and its reversed comparisons. The positive factors 46 and 6 preserve order, and Theorem 217.1 supplies the exact value. No search for a limiting trajectory is involved. The domains contain genuinely irrational payoffs and values. At $(t,r,b)=(t_c,r_c,18/23)$ choose $v=1/20+(s-1)/10000$. It lies in $\mathcal N$ and gives

$$
V=-1477/10580000-s/460000<0.
\tag{217.21}
$$

An interior point of $\mathcal S$ has ALL FOUR parameters irrational:

$$
t=2/3-(s-1)/1000,\quad r=s/3,\quad b=3/4+(s-1)/1000,\quad v=2/3+(s-1)/1000,
\qquad V=(1003/18000)(1-s)<0.
\tag{217.22}
$$

Exact field order verifies these strict inclusions and equalities. Thus rational-angle finiteness and rational payoff scaling are not hypotheses of the theorem; its uniform real-domain proof applies even though exploratory work began with rational-angle reductions. The real-domain identity does not posit an algorithm for arbitrary exact-real representations. $\square$

**Corollary 217.3 (The native bracket's lower endpoint is exact).** At $(t,r,b,v)=(t_c,r_c,18/23,1/20)$ the full optimized physical value, with all starts and free terminals, is exactly $V=-3/21160$. Thus the LOWER endpoint of (216.13) is the value, with the all-horizon bounds of (217.4).

Proof. This point lies in $\mathcal N$; substitute $v=1/20$ in (217.4). The already known full endpoint product (216.14), reproduced by both supplied checkers, is

$$
Q_{\mathcal N}=\frac1{460}\begin{pmatrix}-3&457&-3\\-463&-3&-463\\-3&457&-3\end{pmatrix}.
\tag{217.23}
$$

All eight simple period-cycle means equal $-3/460$; the exact replay reconstructs and resums a closed 46-edge Bob path of that cost. It changes states within the physical period, whereas all three constant-state physical responses cost zero. This product and mixed Bob diagnosis are inherited from Corollary 216.3 and its earlier cap audit. A period alone supplies a lower witness for Alice's optimum. The new 39-column ALL-word upper certificate, with actual clock/start/preparation/loop transfer, is what upgrades that witness to an exact optimized value. Whole-path Bob minimization remains essential. $\square$

### 217.2. Source credit, independent replay and remaining original question

The research worker assigned `q61-negative-threshold` supplied the new 39-column native-slab certificate, the seven-column full-box certificate, the analytic all-horizon proof and exact threshold consumers. Its complete proof bytes have SHA-256 `02e2a30ed91c2798b45bc29b06a70575b4877914f2a2ddce36ad9f56bca9162f`. The separate context-informed reviewer assigned `q61-negative-audit` approved both results, wrote `independent_check.py` without importing the author checker or discovery code, used integer-isqrt field ordering, and independently enumerated all box vertices for each affine extremum. Its approved audit bytes have SHA-256 `30493c3eb9b9e831d973391d013967f36f8f414c12b9cb59f0c9438effa36efa`. The native and six-edge certificate hashes are respectively `fb3ceec5112d18f24d3c3d1972173f86d33cffb30a6f66cd23aebd059e02c94d` and `5c1c8667463b512b21db726a2d60407f92fe297b187a861cd75e6bb3bed120cc`.

Attribution is source-derived: §§203/206/208 supply conditional native maps and physical entry/loop transfer; §213 supplies the both-index Y convention, literal strict chamber and original eleven-edge object; (214.9)–(214.17) and (215.4)–(215.7) supply the one-dominator affine potential, physical reductions, actual L/RL entry and 46-edge word. Short single-axis cycles are also prior source techniques, including §§203/209. The new content is the certified domains and exact rates with the displayed uniform constants, not invention of periodic words or affine potentials. §216 retains credit for its all-toll zero-cap decision, native toll contact, strict-negative bracket and complete mixed-state product. Its cap criterion is consistent with $v>1/23$ throughout $\mathcal N$; no zero-face conclusion is contradicted.

The author and auditor read Theory `18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5` and the pinned arXiv v1 HTML. Their original source receipts, exact excerpts and hashes remain in the packet. Preparation additionally read immutable `e0db3410cc04388b8cc6a4e60d441ad438227eac` and accepted §216 at `88a0f6fefcc0336b510499074308610a5435762b`; the target volume is byte-identical at those two later pins and extends the older reviewed volume without changing its prefix. The [preparation source receipt](../../../replay/q61-exact-negatives/source-receipt.json) records the exact blob lengths, hashes, source ID and capacity. No newly retrieved paper, newest-version assertion, exhaustive later-literature search or external priority claim is made. Meyerovitch and Young retain authorship of the original question and paper; source licenses remain unchanged and repository additions follow Apache-2.0.

The portable packet preserves original proof, programs, static JSON certificates and independent review evidence byte for byte, in sibling directories so that the independent checker's original relative inputs remain valid. With assertions enabled, from any current directory use the paths from the checkout:

```sh
python3 -I -B replay/q61-exact-negatives/q61-negative-threshold/verify.py
python3 -I -B replay/q61-exact-negatives/q61-negative-audit/independent_check.py
```

Both programs use only the Python standard library, read the frozen data and write JSON to stdout. The observed author `replay-output.json` and audit `independent-replay.json` are preserved; preparation reruns both exact programs from an unrelated directory and checks byte equality to those outputs. The audit output retains all 552 upper slacks, exact minima/maxima, raw period rows/predecessors, both eigenidentities, chamber minima, closed negative threshold contacts, the full native product, all eight cycle means and an actual closed Bob path. Its supplementary exhaustive horizons $0,\ldots,6$ over all eleven Alice letters and all twelve starts at two fixtures check implementation consistency; they do not replace the universal proof. Duplicate author stdout in the audit directory is omitted from this essential packet because it is byte-identical to the preserved author output. Original manifests are historical receipts, not promises that omitted duplicate artifacts or their original absolute paths are part of the portable packet; the packet manifest records its actual contents.

These are context-informed ordinary mathematical derivations and a separate exact review, with preparation replay rather than a new independent review. No blind/model-diverse consensus, Pro review, Lean/kernel acceptance, frozen coverage or arbitrary-input Q6.1 completion is claimed. Main-repository [PR #43281](https://github.com/the-omega-institute/trureturing/pull/43281), merge `338f2bbc502a672036225eb6ee3ff513f7b68b87`, concerns only §213's same-clock reachable-residual witness and does not verify the present exact-value claims. Finite affine upper potentials do not assert finite all-word scoring, and the earlier residual obstruction remains compatible with these optimized values.

The precise formalization targets for existing Requests [#1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930) are Theorem 217.1, Proposition 217.2 and Corollary 217.3 with the EXACT two domains, full original graph, whole responding Bob walk, physical durations, every horizon, all twelve independently prescribed/free starts, both free terminals, and closed threshold equalities. The rest of the chamber and the all-toll family's other negative values/thresholds remain outstanding, as do arbitrary primitive graph pairs/payoffs, a terminating exact algorithm for ALL original Q6.1 inputs and universal field membership. Periodic asymptotic attainment does not settle the particular $Y^\dagger_{(H,G)}$ shift, its soficity or Q6.2.

## 追加锚（本行以下为增补区）

## 218. Narrow-radius three-matrix field membership and strict pair deletion

This addition uses immutable Theory `aca843a789e4e279346b38c349f39ba24a06f3fd`. It concerns the literal offline game of Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4 and equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). Alice fixes a whole legal walk before Bob minimizes over his whole responding walk. Both terminal vertices are free. The results below extend a bounded physical class; unrestricted Q6.1 remains outstanding.

### 218.1. Physical matrices, finite reflection orbits and exact values

Let $F\subseteq\mathbb R$ be a field, $p,q,R>0$ and $t_P,t_N,t_J\in F$, with $p,q,R\in F$. Alice has any finite primitive directed multigraph, with parallel edges retaining identity. Each edge has duration one and carries one of exactly three distinct physical matrices, all three types occurring. Bob has exactly two states and all four transitions, including both loops. Row is Bob source and column is Bob destination:

$$
Q(\delta,t)=\begin{pmatrix}t+\delta/2&t+\delta/2+R\\t-\delta/2+R&t-\delta/2\end{pmatrix},\qquad
P=Q(p,t_P),\quad N=Q(-q,t_N),\quad
J=\begin{pmatrix}t_J+R&t_J\\t_J&t_J+R\end{pmatrix}.
\tag{218.1}
$$

For a whole Alice word $w=e_1\cdots e_n$, use $(T_eA)_j=\min_i(A_i+M_e(i,j))$ and $W(w;A)=\min_j(T_{e_n}\cdots T_{e_1}A)_j$. Free Bob start is $A=(0,0)$; prescribed Bob start $i$ is $A_i=0$, $A_{1-i}=+\infty$. Let $A_n$ be the maximum of $W$ over the actual legal words with the specified or free Alice start, and $V=\lim_n A_n/n$. These recurrences retain every matrix entry and follow by splitting off the last Bob edge. They give no observation of Bob's realized state to Alice.

For a finite score row put $x=A_0-A_1$, $m=(A_0+A_1)/2$, and $c(y)=\operatorname{clip}_{[-R,R]}(y)$. Both incoming candidates in both columns give

$$
\begin{array}{c|c|c}
 &x'&m'-m\\ \hline
P&c(x+p)&t_P-|x+p-x'|/2\\
N&c(x-q)&t_N-|x-q-x'|/2\\
J&-c(x)&t_J-|x-c(x)|/2
\end{array}
\qquad W=m-|x|/2.
\tag{218.2}
$$

All boundary ties agree. A reset for $P,N$ means a **strict** clip; equality at a guard endpoint is uncut. $J$ is a genuine slope $-1$ reflection on the positive-length interval $[-R,R]$, with no reset there. Every output lies in that strip; a fixed Bob start's first physical row has difference $+R$ or $-R$. Neither a reset nor a cycle boundary restarts Bob or discards $m$.

**Theorem 218.1 (A bounded three-physical-matrix class).** If $0<R\le\min(p,q)$, the reachable signed scoring graph is finite and the original value belongs to $F$, for arbitrary rewards and arbitrary finite primitive Alice control. For represented $K=\mathbb Q(\sqrt2)$ inputs, exact exploration computes $V$, an eventually periodic legal Alice word attaining its limiting rate, and all comparisons $V\ge z$, $V\le z$, $V=z$ for represented $z\in K$. Either player's start may independently be prescribed or free; both endpoints at termination remain free. No bounded uncut lifespan is assumed.

*Proof.* Between strict clips write $u=|x|\in[0,R]$. Uncut $P$ requires $x\le R-p\le0$ and has $x+p\ge p-R\ge0$, hence $u'=p-u$. Similarly uncut $N$ gives $u'=q-u$, while $J$ gives $u'=u$ and a strict clip gives $u'=R$. This includes $p=R$, $q=R$, $x=0$ and endpoint contacts. The two reflections $r_p(u)=p-u$, $r_q(u)=q-u$ have, for $d=|p-q|>0$, orbit from $z$ contained in

$$
(z+d\mathbb Z)\ \cup\ (p-z+d\mathbb Z).
\tag{218.3}
$$

Their product translates by $p-q$. Seeds $0,R$, intersected with $[0,R]$, therefore give at most $4(\lfloor R/d\rfloor+1)$ candidate magnitudes and twice as many signed differences. If $p=q$, each seed has orbit contained in $\{z,p-z\}$, giving at most four magnitudes. This is the finite two-reflection orbit lemma already used in [§63](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#63-two-physical-matrices-force-field-membership), applied to magnitude dynamics. The sign is retained in the scoring graph, and actual guards and Alice edge legality are enforced, so the over-cover introduces no fictitious paths.

Explore $(\text{actual Alice vertex},x)$ from the actual initial vertex and $x=0$, retaining all edges and the true gains (218.2). The greatest reachable cycle mean $\lambda$ is a finite maximum of sums in $F$ divided by positive integer physical durations. Cycle deletion bounds all length-$n$ gains above by $n\lambda+O(1)$; a path to a maximizing cycle, its repetitions and an unfinished cycle prefix give $n\lambda-O(1)$ at every sufficiently large horizon. The bounded terminal correction $|x|/2\le R/2$ proves $V=\lambda\in F$ and limiting periodic attainment, rather than exact optimization of every finite horizon by one word.

For each nonempty word, replacing only the first edge of a free-start minimizing Bob walk by the edge from a prescribed vertex to the same destination gives

$$
0\le W_{\rm fixed}(w)-W_{\rm free}(w)\le
D:=\max_{e,i,i',j}|M_e(i,j)-M_e(i',j)|.
\tag{218.4}
$$

Completeness ensures legality. Primitive common-length Alice connectors transfer starts: their finite incoming row changes subsequent scores by only a bounded amount, because min-plus updates are monotone, additively homogeneous and nonexpansive in sup norm. The time change is fixed. This transfers the value and an attaining periodic tail; it does not require identical score phase after the connector. Alternatively fixed Bob starts can seed the actual post-first-edge rows. Rational-pair ordering, equality, floors and finite cycle means in $K$ are effective, proving the algorithmic claims. $\square$

The signed clipping normal form, physical matrices and finite weighted-cycle method are antecedents, particularly [§97, (97.8)–(97.9) and Theorem 97.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy). Its unguarded orientation-lift criterion need not hold here: for one Alice vertex, irrational $p/q$ gives opposite translation loops of rational rank two on a sheet. The narrow physical guards supply the new reduction to two magnitude reflections. Full-guard translation occupation matching in §27 is also prior. No finiteness assertion is made for wider reflected classes.

### 218.2. A sharp closed reward interval with every-horizon bounds

Put $s=\sqrt2$, $p=1$, $q=s$, $R=3/4$, $t_P=t_N=1$, $t_J=\rho$. Alice has one vertex with the three loops. Thus both graphs are primitive, Bob is complete on two states, and the actual matrices are

$$
P=\begin{pmatrix}3/2&9/4\\5/4&1/2\end{pmatrix},\quad
N=\begin{pmatrix}1-s/2&7/4-s/2\\7/4+s/2&1+s/2\end{pmatrix},\quad
J_\rho=\begin{pmatrix}\rho+3/4&\rho\\\rho&\rho+3/4\end{pmatrix}.
\tag{218.5}
$$

**Theorem 218.2 (Exact value and sharp domain).** For every real $\rho$ in the closed interval $\rho_0=7/2-2s\le\rho\le1$, put $\lambda=(3+\rho)/4$. At every integer $n\ge0$ the optimized literal scores satisfy

$$
n\lambda-\tfrac12\le A_n^{\rm free}\le n\lambda,\qquad
n\lambda-\tfrac12\le A_n^{\rm fixed}\le n\lambda+s+\tfrac34.
\tag{218.6}
$$

Consequently $V=\lambda$ for all permitted starts, with both terminals free. The formula $V=(3+\rho)/4$ holds **exactly** on this closed interval. For represented $\rho,z\in K$, domain tests and exact output terminate and, on the domain, $V\ge z\iff3+\rho\ge4z$ and $V\le z\iff3+\rho\le4z$, including equality.

*Proof.* From free zero the following are exactly the nine reached differences; entries are (successor index, true mean gain), and $*$ means a strict clip. $J$ sends every difference to its negative with gain $\rho$.

$$
\begin{array}{c|c|c|c|c}
i&x_i&P&N&J\\ \hline
0&0&(1,7/8)^*&(2,11/8-s/2)^*&(0,\rho)\\
1&3/4&(1,1/2)^*&(3,1)&(2,\rho)\\
2&-3/4&(4,1)&(2,1-s/2)^*&(1,\rho)\\
3&3/4-s&(5,1)&(2,7/4-s)^*&(6,\rho)\\
4&1/4&(1,3/4)^*&(2,3/2-s/2)^*&(7,\rho)\\
5&7/4-s&(1,s/2)^*&(2,9/4-s)^*&(8,\rho)\\
6&s-3/4&(1,5/4-s/2)^*&(2,1)&(3,\rho)\\
7&-1/4&(1,1)&(2,5/4-s/2)^*&(4,\rho)\\
8&s-7/4&(6,1)&(2,1/2)^*&(5,\rho)
\end{array}
\tag{218.7}
$$

Every listed state is reached by following the table from zero. In particular $P$ at $-1/4$ and $N$ at $s-3/4$ are uncut boundary ties. Set $a=(1-\rho)/4$, so $0\le a\le s/2-5/8<1/12$ and $\lambda=1-a$. On this exact state order use

$$
H=(-1/8+3a,\ 2a,\ a,\ a,\ 0,\ 0,\ 2a,\ 3a,\ 3a).
\tag{218.8}
$$

Substitution in (218.7) gives $\lambda+H_i-g-H_j\ge0$ for every edge. The only tight nontrivial parameter restriction is $s-5/4-2a\ge0$, exactly $\rho\ge\rho_0$; the other slacks follow from $0\le a\le s/2-5/8<1/12$ (their full exact list is retained in the approved proof and replay). Also $H_i+|x_i|/2\ge H_0$: at nonzero states $H_i\ge0$, $|x_i|/2\ge1/8$, and $H_0\le1/8$. Telescoping, including the physical terminal minimum, gives $W(w)\le n\lambda$ for **every** word, allowing arbitrarily many resets.

For the lower bound prefix $P$ from zero reaches $+R$ with mean gain $7/8$, then repeat the physical eight-edge word $C=NPJPNPJP$. Its trajectory is

$$
3/4\to3/4-s\to7/4-s\to s-7/4\to s-3/4
\to-3/4\to1/4\to-1/4\to3/4.
\tag{218.9}
$$

All eight steps are uncut, including contacts; gain is $6+2\rho=8\lambda$. Its prefix gain deviations from $h\lambda$, $h=0,\ldots,8$, are $0,a,2a,-a,0,a,2a,-a,0$. For $n=1+8k+h$, $0\le h<8$, the predetermined word $PC^\infty$ therefore gives $W\ge7/8+(n-1)\lambda-a-3/8=n\lambda-1/2$. This retains every unfinished period and both free Bob endpoints. At $n=0$ the score is zero. Equation (218.4) has $D=s+3/4$, from all row-entry differences of (218.5), proving the fixed-start bounds.

For sharpness, the six-edge physical return $B=NPNPJP$ from $+R$ has gain $\rho+25/4-s$, returns to $+R$, and has exactly one strict reset, on its third letter. Prefix $P$ reaches it. Its rate minus $\lambda$ is

$$
\frac{\rho+25/4-s}{6}-\frac{3+\rho}{4}
=\frac{\rho_0-\rho}{12}.
\tag{218.10}
$$

It strictly exceeds the formula for every $\rho<\rho_0$ and ties at the left endpoint. For $\rho>1$, $J^\infty$ from physical zero has rate $\rho>\lambda$, tying at $1$. The interval is therefore exact. For example $\rho=4/5+(s-1)/100$ is an irrational interior input with $V=379/400+s/400$. $\square$

**Proposition 218.3 (Strict barrier to pair deletion).** On $[\rho_0,1]$, deleting one actual Alice loop, with all remaining physical costs and endpoint conventions retained, gives

$$
V(P,N)=\frac{6-s}{5},\qquad V(P,J)=V(N,J)=\frac{1+\rho}{2}.
\tag{218.11}
$$

For $\rho<1$ all three are strictly less than $V(P,N,J)=(3+\rho)/4$. At $\rho=4/5$ the full value is $19/20$, whereas the pair values are $(6-s)/5,9/10,9/10$. At the closed threshold $z=19/20$ the full comparison $V\ge z$ is true and every pair comparison is false.

*Proof.* Restrict the actual table (218.7), retaining zero and all reached states. For $PN$ the state order is $0,3/4,-3/4,3/4-s,1/4,7/4-s$. With $\lambda_{PN}=(6-s)/5$ the potential

$$
H_{PN}=(1/8,\ 9/20-s/5,\ -1/5+s/5,\ 13/20-2s/5,\ 0,\ 17/20-3s/5)
\tag{218.12}
$$

has, in $P,N$ order, edge slacks $(0,3/20+s/10)$, $(7/10-s/5,0)$, $(0,1/5+3s/10)$, $(0,3/10+s/5)$, $(0,(s-1)/10)$, $(8/5-11s/10,0)$, all nonnegative. The native five-edge cycle $NPNPP$ from $+R$ has gain $6-s$, including resets at letters three and five; prefix $P$ reaches its phase. There is no uncut directed cycle in this pair graph.

For the reflected pairs put $b=(1-\rho)/2$, $\mu=(1+\rho)/2$. In state orders $(0,3/4,-3/4,1/4,-1/4)$ and $(0,-3/4,3/4,3/4-s,s-3/4)$, respectively, take $H_{PJ}=(7/8-\mu,0,b,0,b)$ and $H_{NJ}=(11/8-s/2-\mu,0,b,0,b)$. All twenty inequalities $\mu+H_i-g-H_j\ge0$ hold; substitution at both endpoints suffices since every slack is affine in $\rho$. The uncut cycles $JPJP$ from $+R$ and $JNJN$ from $-R$ have four physical steps and gain $2+2\rho$, reached by $P$ and $N$. Bounded end corrections and (218.4) give equality for free or prescribed Bob starts.

The least full-minus-$PN$ gap is $(17-12s)/40>0$, since $289>288$. Either reflected-pair gap is $(1-\rho)/4$, positive for $\rho<1$ and zero at $1$. At $4/5$ the gaps are $(4s-5)/20>0$ and $1/20$. This disproves replacing a full value by the maximum of its two-matrix restrictions, or its closed comparison by their disjunction. It claims no minimal scalar alphabet, period or universal hardness. $\square$

**Proposition 218.4 (An unattained resetting-return supremum).** At $\rho=4/5$ the best uncut simple-cycle rate is $19/20$ and the best resetting simple-cycle rate is $47/40-s/6<19/20$. Every reset-containing closed walk has rate strictly below $19/20$, but their supremum, already over first-reset self-returns from $+R$, is $19/20$ and is not attained.

*Proof.* The finite graph (218.7) has 30 simple cycles, 11 uncut and 19 resetting. Exact enumeration with parallel letter edges retained gives the stated maxima; $B=NPNPJP$ attains the resetting simple maximum, with duration six and gain $141/20-s$. The table and replay make this finite computation reproducible. Any reset-containing closed walk decomposes into simple cycles, at least one resetting, and its rate is their positive-duration weighted average. It is therefore strictly below $19/20$. State zero, apart from its $J$ loop, is transient and cannot contribute a reset-containing closed walk.

Nevertheless $C^kP$ from $+R$, $k\ge0$, returns to $+R$ and has its first strict reset only on its final $P$. Its true duration, gain and rate are

$$
8k+1,\qquad8k\frac{19}{20}+\frac12,\qquad
\frac{19}{20}-\frac{9/20}{8k+1}\ \nearrow\ \frac{19}{20}.
\tag{218.13}
$$

Finite reset profiles thus do not imply finitely many first-reset arrows or a bound on their physical durations. The expanded signed graph has nine states and 27 **unit-duration physical** edges; its cycle-mean algorithm does not require the reset supremum to be attained or separated from the uncut rate. $\square$

### 218.3. Attribution, replay and precise remaining scope

The supplied research `q61-three-matrix-membership/proof.txt` and the separate context-informed `q61-three-matrix-membership-audit/audit.txt` have SHA-256 `e5aecc8ba7a17a956dea5a89fae4488ec1315d1ed1dd5109a16981b714b10ed2` and `ed053b17aa60d7529e61d439b4fd04e3dc66a25bcd63ca68fc3ab72e12bd0c21`, respectively. The audit approved the stated theorems, pair values and reset analysis with their hypotheses; owner acceptance and publication are separate decisions. Its independent checker constructs successors by literal matrix column minima without importing author code. Preparation preserves the essential proof/program/output/review files byte for byte in the [replay packet](../../../replay/q61-three-matrix-membership-218/manifest.json); its [source receipt](../../../replay/q61-three-matrix-membership-218/source-receipt.json) records the requested pin, source identity and equality of the relevant volumes with the earlier author/audit pin `1cfb207a24cbc172890aef5009f46c164ccecaff`.

Credit belongs to §63 and the original two-matrix ancestor proof §3 for the finite two-reflection orbit lemma, §97 for physical clipping and finite-cycle methods, and §27 for earlier translation occupation matching. §§63–65 already supply two-matrix membership, effective mortality and the later arbitrary-controller exact-value algorithm; mortality alone is not a reset-versus-uncut comparison oracle. The affine reward/displacement sufficient certificate in the ancestor fails at this example: the two equal translation rewards force slope zero and baseline $1$ on each orientation sheet, while the two $J$ crossings would force $\rho=1$. This failure is not nonmembership. §22's promised-$K$ fixed-alphabet exact-output impossibility uses complete **nine-state** Bob; §§216–217 concern the literal eleven-edge **three-state** Bob family and retain their cap and exact-negative conclusions. None is relabeled as two-state hardness or nonmembership.

Meyerovitch and Young retain authorship of the original question and CC BY 4.0 paper; source licenses are unchanged and repository additions follow Apache-2.0. The earlier author and auditor checked arXiv v1; preparation makes no fresh latest-version or exhaustive literature/priority claim. The new content here is the narrow-radius magnitude reduction and the explicit sharp three-matrix/pair-deletion/reset example. This is ordinary mathematical proof and exact arithmetic evidence, without Pro, blind/model-diverse consensus, Lean/kernel acceptance or frozen coverage.

The portable wrapper runs both preserved programs with assertions enabled, in their proper directories, and checks their output hashes against the approved evidence:

```sh
python3 -I -B replay/q61-three-matrix-membership-218/replay.py
```

Both use standard-library exact rational pairs in $K$ and rational-square ordering. The independent replay checks all 27 physical transitions, all simple cycles, the exact interval, all printed potentials and terminal inequalities, native-clock words, first-reset returns and a genuinely constrained primitive Alice product. It also checks 147 generic normal-form cases, 1,333 word/start cases against 115,082 complete Bob walks, and finite-horizon crosschecks. These checks support the implementation; the proofs supply the universal quantifiers. Preparation reruns are not a new independent review.

Existing Requests [#1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930) is the proposed formalization link for exactly Theorems 218.1–218.2 and Propositions 218.3–218.4: the three matrices (218.1), the closed radius hypothesis, actual primitive Alice control, whole offline Bob response, independent prescribed/free starts, free terminals, native unit durations, the sharp closed reward interval and every-horizon bounds, exact pair values and strictness only below $\rho=1$, and the unattained reset-return supremum with (218.13). No new request, completion, atom ID or coverage is asserted by this preparation. Arbitrary three-matrix/two-state membership, independent third interior translations, wide reflected classes, two-state hard comparison reductions and unrestricted Q6.1 remain outstanding. These results do not settle Question 6.2 or soficity of the original optimizing shift.

## 追加锚（本行以下为增补区）

## 219. Sharp signed-profile width and the wide centered-reflection cap

This append is prepared against immutable Theory `a96cb6b2dda5d2195d0cfbc398ed4807e2d0c2e1`, after accepted §218. It extends Theorem 218.1 from $R\le\min(p,q)$ to the full strict width $2R<p+q$, and gives a sharp reflection-reward cap in a specified infinite-profile class. Existing text and numbering remain intact. The separate audit report approves the underlying proof within its stated hypotheses, with two nonblocking reporting clarifications incorporated below. This prepared append remains an ordinary mathematical proposal; it has not itself received a separate proof audit or publication acceptance.

The original source is Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4 and equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6), [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). Alice fixes her **whole** legal walk before Bob minimizes over his **whole** legal responding walk. Both terminal vertices are free. The question asks separately for exact output and field membership; infinite profile reachability alone refutes neither.

### 219.1. Physical matrices and the strict-width extension

Let $p,q,R>0$, with $p/q$ irrational, and let $t_P,t_N,\rho$ be real rewards. The physical matrices are

$$
Q(\delta,t)=\begin{pmatrix}t+\delta/2&t+\delta/2+R\\t-\delta/2+R&t-\delta/2\end{pmatrix},\qquad
P=Q(p,t_P),\quad N=Q(-q,t_N),\quad
J_\rho=\begin{pmatrix}\rho+R&\rho\\\rho&\rho+R\end{pmatrix}.
\tag{219.1}
$$

Bob has exactly two vertices and all four transitions, including both loops; rows are sources and columns destinations. Alice has a finite primitive directed multigraph; each edge has physical duration one and carries one of these three distinct matrices, with all three types occurring. Parallel edges retain identity. When asserting field membership, all six parameters belong to a real subfield $F$. Algorithmic statements use represented $K=\mathbb Q(\sqrt2)$ in its positive real embedding, with rational pairs, exact order and equality.

For a whole legal word $w=e_1\cdots e_n$, set $(T_eA)_j=\min_i(A_i+M_e(i,j))$. The terminal score is $W(w;A)=\min_j(T_{e_n}\cdots T_{e_1}A)_j$. Free Bob start uses $A=(0,0)$, and prescribed start $i$ uses $A_i=0,A_{1-i}=+\infty$. Splitting off the last Bob edge proves that this is the minimum over all complete legal responses. Let $A_n$ maximize that score over Alice's legal length-$n$ words, with her specified or free start. No entry is removed and Alice observes no realized Bob state.

For finite rows put $x=A_0-A_1$, $m=(A_0+A_1)/2$ and $c(y)=\operatorname{clip}_{[-R,R]}y$. The literal column minima give

$$
\begin{array}{c|c|c}
 &x'&g=m'-m\\ \hline
P&c(x+p)&t_P-|x+p-x'|/2\\
N&c(x-q)&t_N-|x-q-x'|/2\\
J&-c(x)&\rho-|x-c(x)|/2
\end{array}
\qquad W=m-|x|/2.
\tag{219.2}
$$

Every output lies in $I=[-R,R]$, where $J$ is an exact reflection with gain $\rho$. A translation reset is a **strict** clip; endpoint equality is uncut. Prescribed Bob starts give a finite physical row with $x=\pm R$ after their first edge. The signed scoring graph has vertices $(\text{actual Alice vertex},x)$ and edges weighted by the true scalar gain $g$; its finiteness does not mean that the accumulated scalar $m$ takes finitely many values.

**theorem 219.1 (Strict-width finite graph for arbitrary Alice control).** Suppose $2R<p+q$. For arbitrary rewards in $F$ and the arbitrary finite primitive Alice controller just specified, the actually reachable signed scoring graph is finite. The literal offline value $V=\lim_n A_n/n$ is its greatest reachable physical cycle mean, belongs to $F$, and has an eventually periodic legal Alice word attaining its limiting rate. For represented $K$ data an algorithm terminates with the exact value, such a word, and every closed comparison $V\ge z$, $V\le z$, $V=z$ for represented $z\in K$. Either player's start may independently be prescribed or free; both terminal vertices remain free.

*Proof.* Put $L=p+q$. During an uncut stretch start $o=1$, flip $o$ at each $J$, and write $y=ox$. A $J$ leaves $y$ unchanged; $P,N$ respectively change it by $op,-oq$. Thus possible coordinates lie on signed translation paths in $I$, with increments in $\{p,-p,q,-q\}$ and seed $0,+R$ or $-R$. This coordinate argument does not erase any physical edge, duration or reward.

Projection modulo $L$ is injective on $I$ because $2R<L$. The increments $p,-q$ are one forward step of $T(\theta)=\theta+p\pmod L$, and $-p,q$ one backward step. Irrational $p/q$ implies irrational $p/L$, so each seed's orbit is injectively indexed by $\mathbb Z$. The allowed indices are those whose phases lie in the proper closed arc $C=I\pmod L$. Every signed translation path is therefore a path in a subgraph of the nearest-neighbor integer line; it may backtrack, but cannot jump across a missing index.

Let $H$ be the nonempty open complementary arc. Irrational rotation has dense positive orbits: pigeonhole gives a positive power with nonzero signed distance to the identity arbitrarily small, and its successive multiples form an arbitrarily fine circle mesh. The same argument applies to every initial phase. Hence the open sets $T^{-j}H$, $j\ge0$, cover the circle. Compactness gives some finite $N\ge1$ with

$$
\bigcup_{j=0}^{N}T^{-j}H=\mathbb R/L\mathbb Z.
\tag{219.3}
$$

No $N+1$ consecutive indices are allowed. Each connected component has at most $N$ vertices; a stretch from one seed reaches at most $N$ possible $y$ and $2N$ possible $x$. A strict clip begins a new stretch at $+R$ or $-R$. Thus the three seeds give at most $6N$ possible differences, and at most $6N|\mathcal V_A|$ product vertices. This is an over-cover only: actual exploration starts at zero and the actual Alice start, and keeps every legal edge of (219.2), including closed ties and all strict clipping losses.

Let $\lambda_*$ be the largest reachable cycle mean of this finite graph. Each simple cycle has gain in $F$ and positive integer physical duration; their finite maximum belongs to $F$. Cycle deletion bounds every length-$n$ gain above by $n\lambda_*+O(1)$. A path to a maximizing cycle, its repetitions and every unfinished period give $n\lambda_*-O(1)$ at all sufficiently large horizons. The terminal correction is bounded by $R/2$, proving $V=\lambda_*$. Exact breadth-first exploration in $K$ terminates by the proved finiteness; exact finite cycle means and comparisons then terminate. No effective real-field oracle is assumed for arbitrary $F$.

For every nonempty fixed Alice word, replacing only the first edge of a free-start minimizing Bob walk by the edge from a prescribed start to the same first destination gives

$$
0\le W_{\rm fixed}(w)-W_{\rm free}(w)\le D,
\qquad D=R+\max(p,q).
\tag{219.4}
$$

This uses completeness and same-column row differences, and changes no later edge. Alternatively explore the actual post-first-edge rows. For finite incoming rows, $\|T_wA-T_wB\|_\infty\le\|A-B\|_\infty$ by monotonicity and additive homogeneity. Fixed primitive Alice connectors and this nonexpansiveness transfer limiting rates and periodic tails between her starts, with a bounded score change and fixed time change. Free starts are a finite maximum. No online or spliced Bob response is introduced. $\square$

**corollary 219.2 (Sharp reachability cutoff, including equality).** With one Alice vertex and all three loops, irrational $p/q$ gives a finite reachable signed set from physical zero if and only if $2R<p+q$. At equality and every larger radius there are infinitely many actual reached differences. For rational $p/q$, the signed set is finite at every finite $R$, also under arbitrary finite Alice control.

*Proof.* The finite implication is Theorem 219.1. For $2R\ge L$, the half-open band $[-L/2,L/2)$ contains zero and lies in $I$. From $x$ choose $P$ if $x<L/2-p$ and $N$ otherwise, assigning the tie to $N$. This is addition of $p$ modulo $L$, with no strict clip. Its irrational orbit has distinct phases dense in the band. Every phase is the end of an actual finite prefix from zero, with $J$ still available in the game. For rational $p/q$, choose $d>0$ with $p,q\in d\mathbb Z$. Each oriented stretch lies in one of the three seed cosets of this lattice; their bounded intersections, signs and resets form a finite union. The finite-graph argument applies. Infinite reachability in the irrational wide case asserts neither nonmembership nor impossibility of exact output. $\square$

### 219.2. A sharp cap despite infinitely many reached profiles

For the rest of this subsection Alice has **one vertex with all three independent loops**. Put

$$
L=p+q,\qquad h=\frac{t_P-t_N}{L},\qquad
\lambda=\frac{qt_P+pt_N}{L},\qquad
\rho_c=\lambda-2R|h|.
\tag{219.5}
$$

**theorem 219.3 (Exact closed reflection cap and physical strict returns).** Suppose $p/q$ is irrational, $2R\ge L$ and $|h|\le1/2$. For every real $\rho$, the literal value exists and

$$
V=\lambda\quad\Longleftrightarrow\quad V\le\lambda
\quad\Longleftrightarrow\quad\rho\le\rho_c;
\qquad \rho>\rho_c\ \Longrightarrow\ V>\lambda.
\tag{219.6}
$$

For $\rho\le\rho_c$ and every integer $n\ge0$,

$$
n\lambda-(1/2+|h|)R\le A_n^{\rm free}\le n\lambda,\qquad
n\lambda-(1/2+|h|)R\le A_n^{\rm fixed}\le n\lambda+D.
\tag{219.7}
$$

Both Bob start conventions have the same value and free terminal vertices. If $p,q,R,t_P,t_N\in F$, the solved value $\lambda$ lies in $F$, even when the comparison allows real $\rho$. For represented $K$ inputs the domain and $V\le\lambda$ tests are exact for every represented $\rho$; on $\rho\le\rho_c$, exact output and every comparison to represented $z\in K$ terminate, including equality. Above the cap only $V>\lambda$ and the corresponding failed closed cap are decided here. No arbitrary above-cap exact value or threshold algorithm is asserted.

*Proof.* For one-vertex Alice, $A_{n+m}\ge A_n+A_m$: after an optimal prefix every row entry is at least its terminal minimum, so monotonicity and homogeneity allow concatenation of two maximizing physical words. Finite entries bound $A_n$ linearly; superadditivity gives a limiting rate for every $\rho$. Equation (219.4) transfers it to prescribed Bob starts.

The definitions give $t_P=\lambda+hp$ and $t_N=\lambda-hq$. For a translation shift $d\in\{p,-q\}$, set $z=x+d-x'$. Then (219.2) gives, including strict clips,

$$
g-\lambda=h(x'-x)+hz-|z|/2\le h(x'-x).
\tag{219.8}
$$

For $J$ and $\rho\le\rho_c$, $g-\lambda=\rho-\lambda\le-2R|h|\le-2hx=h(x'-x)$. Summing from physical $m_0=x_0=0$ gives $W\le n\lambda+hx_n-|x_n|/2\le n\lambda$ for every whole word. This upper inequality also holds wordwise under any controller; the equality construction uses the stated one-vertex graph.

The actual uncut rotation of Corollary 219.2 gives, at every horizon, $m_n=n\lambda+hx_n$ and $W_n\ge n\lambda-(|h|+1/2)R$. It is a predetermined infinite Alice word using only $P,N$, independent of Bob's minimizing path. This proves (219.7) and $V=\lambda$ on the closed half-line, and proves $V\ge\lambda$ for every real $\rho$.

For sharpness, if $h=0$ and $\rho>\rho_c=\lambda$, $J^\infty$ from zero has rate $\rho>\lambda$. If $h>0$, choose $\varepsilon>0$ so small that $h(2R-2\varepsilon)+\rho-\lambda>0$. There is an actual uncut translation prefix from zero to $a\in[-R,-R+\varepsilon)$. To see this at every $R\ge L/2$, repeat $N$ if needed to enter the band $[-R,-R+L)$, then use its irrational rotation ($P$ below $-R+q$, $N$ otherwise). The entry step cannot overshoot $-R$, because $q<L$. Density supplies $a$. From $a$, repeat $P$ if needed to enter $[R-L,R)$, then rotate there to $b\in(R-\varepsilon,R]$. Its entry step cannot overshoot $R$, because $p<L$. Call the resulting uncut word $u$, with $k=|u|$.

The physical word

$$
B=uJ\operatorname{reverse}(u)J
\tag{219.9}
$$

returns from $a$ to $a$ without a strict clip. Reversal reverses the letter order and does **not** exchange $P,N$: the same letter of displacement $d_i$ takes $-x_i$ to $-x_{i-1}$ whenever $x_i=x_{i-1}+d_i$. Hence the reflected intermediate states remain in $I$. Its true duration, gain and rate are

$$
|B|=2k+2,\qquad G_B=2k\lambda+2h(b-a)+2\rho,\qquad
\frac{G_B}{|B|}=\lambda+\frac{h(b-a)+\rho-\lambda}{k+1}>\lambda.
\tag{219.10}
$$

The actual prefix reaches $a$; repeated $B$ preserves its phase and adds $G_B$ to the scalar. An unfinished period and the terminal minimum change scores by bounded amounts, so this is a strict lower witness for the literal value. For $h<0$, enter the upper band first and choose $a$ near $+R$, then $b$ near $-R$ in the lower band; now $h(b-a)>|h|(2R-2\varepsilon)$, and the same argument works. There is no fictitious reset or Bob restart. Exact ordered iteration finds these finite words for represented data; density proves termination without a uniform short-period assertion near the cap. Together with $V\ge\lambda$, this proves every equivalence in (219.6). $\square$

**proposition 219.4 (Precise exclusion of eventual periodicity).** Under Theorem 219.3, if $|h|<1/2$ and $\rho<\rho_c$, no eventually periodic Alice word attains $V=\lambda$. If $2R=L$, $0<|h|<1/2$ and $\rho=\rho_c$, the same exclusion holds at the closed boundary.

*Proof.* Every nonempty period induces a continuous projective map $I\to I$, hence a fixed difference $x_*$. The finite row $(x_*/2,-x_*/2)$ returns after the period to itself plus a common scalar $G$; its repeated rate is $G$ divided by the physical period length. Sup-norm nonexpansiveness transfers this rate to any actual finite row after an actual prefix. This auxiliary row computes the rate of a given periodic word; it is not substituted for a physical initial condition in an optimizing construction.

Along its fixed trajectory the nonnegative translation loss in (219.8) is $|z|/2-hz$, strictly positive at every strict clip when $|h|<1/2$. The reflection loss is $\lambda-\rho-2hx\ge\rho_c-\rho$. A period with rate $\lambda$ must have zero total loss after the $hx$ potential telescopes. For $\rho<\rho_c$ it can contain neither $J$ nor a strict clip. A nonempty uncut $P,N$ word has displacement $ap-bq\ne0$, for nonnegative integer counts $a,b$, so cannot close.

At $\rho=\rho_c$, $h>0$, every zero-loss $J$ must take $+R$ to $-R$. Between consecutive $J$ occurrences in a periodic trajectory, an uncut translation word must therefore have displacement $2R=L$. Its counts would satisfy $(a-1)p=(b+1)q$, impossible by irrationality. If $h<0$, the required displacement is $-L$, giving $(a+1)p=(b-1)q$, equally impossible. A period without $J$ was already excluded. This proof needs the strict slope hypothesis; it makes no boundary exclusion claim for all larger radii. Nonperiodic attainment is compatible with exact scalar field output. $\square$

**corollary 219.5 (Critical exact value and a 480-step above-cap certificate).** Put $s=\sqrt2$, $p=1$, $q=s$, $R=(1+s)/2$, $t_P=1$, $t_N=0$. The three matrices are

$$
P=\begin{pmatrix}3/2&2+s/2\\1+s/2&1/2\end{pmatrix},\quad
N=\begin{pmatrix}-s/2&1/2\\1/2+s&s/2\end{pmatrix},\quad
J_\rho=\begin{pmatrix}\rho+(1+s)/2&\rho\\\rho&\rho+(1+s)/2\end{pmatrix}.
\tag{219.11}
$$

For every real $\rho\le1-s$, $V=2-s$ and $n(2-s)-(3+s)/4\le A_n^{\rm free}\le n(2-s)$ for every $n\ge0$, with the prescribed-start bounds of (219.7). Infinitely many actual profiles are reached and no eventually periodic word attains this value, including at $\rho=1-s$. For every real $\rho>1-s$, $V>2-s$. At $\rho=101/100-s$, the exact replay gives a physically reached uncut return of 480 steps, using all three letters, whose rate exceeds $2-s$ by $-33799/24000+(239/240)s>0$.

*Proof.* Here $h=s-1\in(0,1/2)$, $\lambda=2-s$ and $\rho_c=1-s$; apply Corollary 219.2, Theorem 219.3 and Proposition 219.4. For the finite certificate the preserved replay output records the exact prefix, translation word $u$ of length 239 and period $uJ\operatorname{reverse}(u)J$. Its actual phases are $a=218-155s$, $b=359-253s$, its gain is $14201/50-2s$, its rate is $14201/24000-s/240$, and its strict-clip count is zero, both along the prefix and return. The program checks closure, true gain and positive gap using rational-square order. The general strictness for every positive excess is supplied by (219.9)–(219.10), not by this single finite certificate. $\square$

### 219.3. Strict three-matrix advantage beyond the old radius

**proposition 219.6 (A wider finite exact fixture).** With one Alice vertex, set $p=1,q=s=\sqrt2,R=9/8,t_P=t_N=1,\rho=99/100$. Thus $\min(p,q)<R<(p+q)/2$. Retaining every playable entry, the matrices are

$$
P=\begin{pmatrix}3/2&21/8\\13/8&1/2\end{pmatrix},\quad
N=\begin{pmatrix}1-s/2&17/8-s/2\\17/8+s/2&1+s/2\end{pmatrix},\quad
J=\begin{pmatrix}423/200&99/100\\99/100&423/200\end{pmatrix}.
\tag{219.12}
$$

For free or prescribed Bob start and free terminals, the exact full and pair-restriction values are

$$
V(P,N,J)=\frac{2799}{2800},\qquad
V(P,N)=\frac{127}{116}-\frac{2s}{29},\qquad
V(P,J)=\frac{299}{300},\qquad V(N,J)=\frac{199}{200}.
\tag{219.13}
$$

Every pair value is strictly smaller than the full value. At the closed threshold $z=2799/2800$, the full comparison $V\ge z$ is true and every pair comparison is false. The general pair-deletion obstruction is already established by §218; this fixture shows its persistence with genuinely same-sign uncut moves beyond that section's radius hypothesis.

*Proof.* The preserved exact replay explores from physical zero using (219.2). It lists exactly 67 signed states and 201 unit-duration edges, including $-9/8\xrightarrow{P}-1/8$ uncut. In that exact state order it supplies a potential $H$ satisfying $g\le2799/2800+H_j-H_i$ for **every** actual edge $i\to j$. Telescoping with bounded $H$ and the true terminal correction gives the all-word upper limiting bound. The first physical $N$ from zero reaches $-9/8$, retaining its actual clipping loss. There repeat

$$
\mathtt{PPNPNPPNPNPJPNPNPPNPNPPNPNPNPPNPNPPNPNPJPNPNPPNPNPPNPNPN}.
\tag{219.14}
$$

This 56-edge period returns to $-9/8$, with 54 translation letters, two $J$ letters, no strict clip and gain $54+2(99/100)=2799/50$. It gives the matching lower rate at every horizon up to bounded error.

For each literal two-letter restriction, the same preserved output lists all reached states, an upper potential checked on every edge, and an attaining tight physical cycle. The respective state counts are $35,9,5$, and the recorded cycles are $\mathtt{PPNPNPPNPNPPNPNPNPPNPNPPNPNPN}$ from $-9/8$, $\mathtt{PJP}$ from $0$, and $\mathtt{JNJN}$ from $-9/8$. Their native gains are $127/4-2s$, $299/100$, and $199/50$. These phases are reachable, and the cycles and upper potentials prove the remaining equalities. The full-minus-pair gaps are $(5600s-7729)/81200$, $1/336$ and $13/2800$. The first is positive since $2\cdot5600^2=62720000>7729^2=59737441$; the others are positive rationals. Equation (219.4) transfers starts. This certificate uses full scalar gains and physical durations, not a fit to finite sampled words. $\square$

### 219.4. Sources, replay, provenance and remaining scope

This is `repo-derived` ordinary mathematics extending the pinned Theory mechanisms: §27 supplies complementary-translation rotation and occupation matching; §§63–65 supply prior two-matrix membership, mortality and the arbitrary-controller exact algorithm; §97 supplies physical clipping, affine reward/displacement inequalities and finite-cycle methods. §99 has a width $p+q$ result for a different two-component orientation-preserving switching model. §218 supplies the centered three-matrix narrow-radius magnitude reduction and prior strict pair deletion. The new finite argument handles reversed rotation indices through nearest-neighbor holes; the wide result identifies the exact centered-reflection reward boundary and physically reachable uncut strict returns at every $2R\ge p+q$. §181 already exhibits an interior reflected-cap equality with no eventually periodic optimizer and supplies the fixed-period/nonexpansive proof mechanism used here. General endpoint equality problems in §§180–181 are not thereby solved. No exhaustive novelty or external priority claim is made.

The [preserved packet](../../../replay/q61-width-cap-219/manifest.json) contains the author's `proof.txt`, `replay.py`, `replay-output.json`, `source-receipt.json` and `primary-excerpts.txt` byte for byte. The receipt fixes the six Theory volumes at the requested pin. The paper/game/question are `literature-attested`; the primary paper retains Meyerovitch–Young authorship and CC BY 4.0 attribution, and repository additions follow Apache-2.0. A preparation-time read of the current arXiv abstract page on 12 December 2026 lists only v1 in its submission history; this is a primary-version check, not a later-literature search.

Run both preserved standard-library checkers, with assertions and exact output checks:

```sh
python3 -I -B replay/q61-width-cap-219/verify.py
```

The author checker uses exact rational pairs and rational-square order to verify literal normal forms on sample rows (45 cases), 1,089 word/start cases against 37,320 complete Bob walks, all finite-fixture and pair edges via upper potentials and tight cycles, 54 cap branch-endpoint checks, 1,001 distinct critical-rotation phases and their horizon bounds, and the actual 480-step strict return. Preparation reran these exact bytes and obtained byte-identical output. The [separate audit](../../../replay/q61-width-cap-219/audit/audit.txt) independently checked literal matrix minima without author imports: 384 normal-form cases including branch contacts, 750 cap endpoint/midpoint checks, 15,000 rotation horizons, both signs and closed endpoints of the slope, additional strictly wider actual returns, and a constrained primitive controller with parallel edges. The wrapper reruns its numerical functions unchanged against the preserved exact output; historical host-specific source checks remain recorded in the audit, while preparation separately verifies the immutable pin. These finite checks support the certificates; the proofs supply density, the universal finite-width theorem, all real cap rewards and the nonperiodicity quantifiers.

The carrier is `consensus-rnd:sshx`: the supplied author proof/checker are one contribution; this preparation worker checks source bytes, reruns the preserved checker and prepares the append and request supplement. The separately commissioned context-informed audit approves author proof SHA-256 `281559d3381c498a999c2d89d4348e441454beee74c68fc7270104fdea349298` within its hypotheses, without a mathematical fix. Its sample-versus-branch evidence clarification and its request to retain the existing nine-state exact-output obstruction are incorporated here. Its checker and output are preserved unedited. This is not blind/model-diverse consensus, Pro/Oracle review, Lean/kernel acceptance or frozen coverage; preparation reruns are not a new independent review. Preparation used the repository's Theory volume template and did not ingest or publish anything.

Existing Requests [#1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930) is verified from the preceding §218 publication receipt and its matching [posted supplement](https://github.com/the-omega-institute/trureturing-requests/issues/1930#issuecomment-7634261624). The prospective new locators in source `meyerovitch-young-assignment-threshold-and-coupled-rotation-continuation-v` are `theorem/219.1`, `corollary/219.2`, `theorem/219.3`, `proposition/219.4`, `corollary/219.5` and `proposition/219.6`; these are planned locations, not issued atom IDs or coverage. The request supplement remains a local draft reflecting the received audit, with final publication and native atom receipts still absent.

Universal field membership, arbitrary three-matrix/two-state field membership, independent third interior translations, wide exact values under arbitrary Alice control and arbitrary above-cap values/comparisons remain outstanding here. Accepted Theorem 22.1 already rules out terminating exact output with decidable zero comparison for its complete nine-state Bob family, even with promised values in $K$; this known obstruction is retained, not relabeled as a still-open unrestricted algorithm problem. §§216–217 retain their three-state scope. This append makes no two-state hardness or nonmembership claim, and settles neither Question 6.2 nor soficity of the original optimizing shift.

## 追加锚（本行以下为增补区）

## 220. Complete exact values for the one-vertex wide centered-reflection game

This sequential supplement follows the unchanged §219 append prepared against Theory `a96cb6b2dda5d2195d0cfbc398ed4807e2d0c2e1`. It extends that batch's solved wide cap to a complete value formula for the same centered matrices with **one Alice vertex and all three independent loops**, including every real reward and every actual strict clip. The above-cap limitations recorded in §219 describe that earlier batch; the present extension is confined to this one-vertex family.

Keep the physical matrices (219.1), complete two-state Bob including both loops, native duration one, and the whole-word offline order. Thus $P=Q(p,t_P)$, $N=Q(-q,t_N)$ and $J=J_\rho$, with $p,q,R>0$, $p/q$ irrational and $W=2R\ge L=p+q$. Rewards $t_P,t_N,\rho$ are arbitrary real numbers, without sign restrictions. From physical zero $(0,0)$ use the literal column minima (219.2), actual difference $x\in[-R,R]$, mean score $m$, and free-terminal score $m-|x|/2$. Either Bob start may instead be prescribed. All letters remain playable outside their uncut guards; a closed guard contact is uncut and a strict clip retains its true loss.

Put

$$
\lambda=\frac{qt_P+pt_N}{L},\qquad h=\frac{t_P-t_N}{L},\qquad
\mu=\max\{\lambda,t_P-p/2,t_N-q/2\}.
\tag{220.1}
$$

The translation-only baseline $\mu$ is the existing §64 calculation: the uncut irrational rotation attains $\lambda$ in limiting rate, and the constant $P$ and $N$ words attain their saturated rates $t_P-p/2$ and $t_N-q/2$. This use credits the prior two-matrix result.

### 220.1. Exact count blocks, including unavoidable clipping

**lemma 220.1 (Sharp block allowance and actual periodic returns).** For nonnegative integer counts $a,b$, set $k=a+b$, $D=ap-bq$, and $u_+=\max(u,0)$. Every translation word with these counts, followed by $J$, has mean gain at most

$$
B(a,b)=k\lambda+hD-\frac{(|D|-W)_+}{2}+\rho.
\tag{220.2}
$$

For each count pair an ordering realizes this bound as the rate $B(a,b)/(k+1)$ of a physically reached periodic tail. If $|D|\le W$, it has an uncut mirror period of duration $2k+2$. If $D>W$ or $D<-W$, it has a period of duration $k+1$ whose total clipping distance is exactly $|D|-W$, all on the corresponding endpoint side. The empty block permits $J^\infty$ at zero.

*Proof.* Write $d_i=p$ or $-q$ and $z_i=x_{i-1}+d_i-x_i$ for the signed actual clipping correction. Since $t_P=\lambda+hp$ and $t_N=\lambda-hq$, the translation gain is exactly

$$
k\lambda+hD-\tfrac12\sum_i|z_i|,\qquad
\sum_i z_i=D-(x_k-x_0),\qquad
\sum_i|z_i|\ge(|D|-W)_+.
\tag{220.3}
$$

The final $J$ adds $\rho$, proving the upper bound for every ordering and incoming phase.

For $|D|\le W$, first work on $[0,W]$, starting at $0$ if $D\ge0$ and at $-D$ otherwise. Both this start and its predetermined final point lie in $[0,W]$. While both letter types remain, at least one is uncut-enabled because

$$
[0,W-p]\ \cup\ [q,W]=[0,W]\qquad(W\ge p+q).
\tag{220.4}
$$

Take an enabled letter. Once only one type remains, its monotone remaining trajectory lies between the current and predetermined final points. Thus the resulting word $u$ has an uncut realization after shifting to $[-R,R]$.

This same ordering has an actually reachable feasible start. If $s_j$ are its partial sums, including $s_0=0$, its feasible starting interval is

$$
C_u=[-R-\min_j s_j,\ R-\max_j s_j].
\tag{220.5}
$$

If $C_u$ has positive length, choose a band $[c,c+L]\subseteq[-R,R]$ whose interior intersects it in positive length. From zero, repeated $P$ or repeated $N$, as appropriate, enters the band without clipping: its entry overshoot is less than $p<L$ or $q<L$. On $[c,c+L)$ choose $P$ below $c+q$ and $N$ at or above it. This is an uncut irrational rotation, so an actual finite prefix reaches $C_u$. A possible initial right endpoint enters the half-open band by one $N$.

If $C_u=\{x\}$, some prefix $v$ of $u$ takes $x$ to an endpoint $y\in\{-R,R\}$. Reach $-y$ by repeating the appropriate translation until an actual clip. Reverse $v$ without exchanging its letters: the step of displacement $d_i$ takes $-x_i$ to $-x_{i-1}$. Consequently $\operatorname{reverse}(v)$ takes $-y$ to $-x$ uncut, and $J$ reaches $x$. This includes an empty prefix and uses no fictitious starting phase.

From the reached feasible start, $uJ\operatorname{reverse}(u)J$ returns to it without clipping, with gain $2k\lambda+2hD+2\rho$ and duration $2k+2$. This proves the asserted rate, including endpoint contacts.

If $D>W$, start at $-R$, reached by actual $N$ clips. Use (220.4) until a letter type is exhausted. The $P$ letters cannot be exhausted while an $N$ remains: the predetermined unclipped final point is $-R+D>R$, whereas the remaining negative moves would put it below the current point in the strip. Thus $N$ is exhausted first. The remaining $P$ letters end at $R$, and their nonnegative clipping corrections sum to $D-W$. The word $uJ$ returns exactly to $-R$ with gain (220.2). For $D<-W$, exchange $P,N$ and the two endpoints; all corrections are nonpositive and their absolute sum is $-D-W$. Every preparation prefix retains its scalar score. Bounded unfinished periods and $|x|/2\le R/2$ preserve the rate at all long horizons. $\square$

### 220.2. All rewards, finite exact maximization and closed comparisons

**theorem 220.2 (Complete wide one-vertex value).** Under the setup above, for $a,b\in\mathbb Z_{\ge0}$ put $k=a+b$, $D=ap-bq$ and define

$$
F(a,b)=k(\lambda-\mu)+hD-\frac{(|D|-W)_+}{2}+\rho-\mu,
\qquad
M=\begin{cases}
\rho-\mu+|h|W,&|h|\le1/2,\\
\rho-\mu+W/2,&|h|>1/2.
\end{cases}
\tag{220.6}
$$

The literal optimized finite-horizon mean has a limit, the same for free or either prescribed Bob start, and

$$
V=\mu+\max\left\{0,\ \sup_{a,b\in\mathbb Z_{\ge0}}\frac{F(a,b)}{a+b+1}\right\},\qquad
V=\mu\ \Longleftrightarrow\ V\le\mu\ \Longleftrightarrow\ M\le0.
\tag{220.7}
$$

When $M>0$, find any counts with $m_0=F(a,b)/(a+b+1)>0$ and put $N=\lfloor M/m_0\rfloor$. Then the exact finite formula is

$$
V=\mu+\max_{\substack{a,b\in\mathbb Z_{\ge0}\\a+b+1\le N}}
\frac{F(a,b)}{a+b+1}.
\tag{220.8}
$$

Every candidate at the cutoff is retained, including all ties. A maximizing count pair supplies the physically reached period of Lemma 220.1. If all six inputs lie in a real subfield $\mathbb F$, then $V\in\mathbb F$. For represented $K=\mathbb Q(\sqrt2)$ inputs, exact output, such an attaining period when $V>\mu$, and every closed comparison $V\ge z$, $V\le z$, $V=z$ for represented $z\in K$ terminate. There is no assumption that $V=\mu$ has a periodic optimizer.

*Proof.* First $F(a,b)\le M$ uniformly. If $|h|\le1/2$, (220.1) gives $\mu=\lambda$, and

$$
hD-\tfrac12(|D|-W)_+\le |h|W.
\tag{220.9}
$$

If $h>1/2$, let $c=h-1/2>0$. Then $\mu=\lambda+cp$ and

$$
F(a,b)=\rho-\mu-cLb+\tfrac12\bigl[D-(|D|-W)_+\bigr]
\le\rho-\mu+W/2.
\tag{220.10}
$$

If $h<-1/2$, put $c=-h-1/2>0$. Now $\mu=\lambda+cq$ and

$$
F(a,b)=\rho-\mu-cLa+\tfrac12\bigl[-D-(|D|-W)_+\bigr]
\le\rho-\mu+W/2.
\tag{220.11}
$$

These inequalities also bound every translation-only block of length $k$ by $k\mu+C$, where $C=|h|W$ for $|h|\le1/2$, and $C=W/2$ otherwise.

Let $V_*$ denote the right side of (220.7). Split any whole word from zero into translation blocks followed by $J$, and a final translation-only block. Equations (220.2) and (220.6) bound each completed block by its duration times $V_*$, and the final block by its duration times $\mu+C$. Since $V_*\ge\mu$ and the terminal minimum is at most $m$, every horizon satisfies $A_n\le nV_*+C$. Conversely the actual baseline words give lower limiting rate $\mu$, and every count candidate is an actual periodic-tail rate by Lemma 220.1. Each such tail has a bounded incomplete-period correction at every horizon. Taking the supremum proves existence of the limit and $V=V_*$, without restarting Bob at a block boundary.

Moreover some $F(a,b)>0$ if and only if $M>0$. Necessity follows from $F\le M$. For sufficiency with $|h|\le1/2$, use the empty block if $h=0$. Otherwise $\{ap-bq:a,b\ge0\}$ is dense in $\mathbb R$: arbitrarily large positive multiples of $p$ are dense modulo $q$, and a nonnegative multiple of $q$ supplies the integer correction. Choose $D$ inside $[-W,W]$ sufficiently near the endpoint with sign $h$; then $F=\rho-\mu+hD>0$. For $h>1/2$, take $b=0$ and $ap\ge W$ in (220.10), giving $F=M$ exactly. For $h<-1/2$, take $a=0$ and $bq\ge W$ in (220.11). Thus enumeration by $a+b$ finds a positive witness whenever $M>0$, including arbitrarily small positive margins. The cases $|h|=1/2$ are included in (220.9), not discarded.

If $M\le0$, return $\mu$ directly, including $M=0$. If $M>0$, every length $a+b+1>M/m_0$ has $F/(a+b+1)<m_0$. The finite set in (220.8) contains the witness; it therefore attains the entire supremum. The maximum belongs to the input field. In $K$, rational-pair arithmetic, signs, equality and floors are exact; both the positive-witness search and the finite count cutoff terminate. Lemma 220.1 constructs all its word orderings and reaches exactly; density is used algorithmically only to hit an interval of positive length, and its singleton case is explicit.

Finally the wordwise first-edge comparison (219.4) gives $0\le W_{\rm fixed}(w)-W_{\rm free}(w)\le R+\max(p,q)$, so prescribed Bob starts have the same value. Their actual first row is finite; the same endpoint and band preparations work from its phase. At $V=\mu$ a baseline rotation or saturated constant word suffices, and the precise exclusions of periodic attainment in Proposition 219.4 remain valid. For $|h|\le1/2$, $M=\rho-\lambda+W|h|$ recovers the old closed reflection cap; it is an inherited consequence, while (220.8) supplies the new exact above-cap output. Rational $p/q$ already has a finite exact scoring graph at every radius by Corollary 219.2; the density-based sign criterion here is asserted for the stated irrational case. $\square$

### 220.3. Exact strict-clip separation from eventual uncut control

**proposition 220.3 (A strictly clipped maximizing period).** Take $s=\sqrt2$, $p=s$, $q=1$, $R=5/4$, $t_P=9s/20$, $t_N=-9/20$ and $\rho=0$. The literal matrices are

$$
P=\begin{pmatrix}19s/20&19s/20+5/4\\5/4-s/20&-s/20\end{pmatrix},\qquad
N=\begin{pmatrix}-19/20&3/10\\13/10&1/20\end{pmatrix},\qquad
J=\begin{pmatrix}5/4&0\\0&5/4\end{pmatrix}.
\tag{220.12}
$$

Here $\lambda=\mu=0$, $h=9/20$ and $W=5/2\ge1+s$. The full value and the supremal limiting upper rate among actual infinite words with only finitely many strict clips are, respectively,

$$
V_{\rm full}=\frac{25-2s}{60}=\frac5{12}-\frac{s}{30},\qquad
V_{\rm eventually\ uncut}=\frac{9s}{40},\qquad
V_{\rm full}>V_{\rm eventually\ uncut}>\frac9{32}.
\tag{220.13}
$$

*Proof.* For $k\ge3$, (220.9) bounds every count-block rate by $hW/(k+1)\le9/32$. For $k=0$ the rate is zero. For $k=1$ the largest is $9s/40$, from $P$. At $k=2$, the two-$P$ block has $D=2s>W$ and rate $(25-2s)/60$. The other counts have rates $h(s-1)/3$ and $-2h/3$, both smaller than $9s/40$. The displayed strict comparisons reduce to $50>31s$ and $s>5/4$, proved by $2500>1922$ and $2>25/16$. Theorem 220.2 proves the full optimum.

The actual prefix $NN$ reaches $-5/4$ from zero with one strict clip. There repeat $PPJ$: the first $P$ is uncut, the second clips strictly with overshoot $2s-5/2>0$, and $J$ returns exactly to $-5/4$. Its gain is $5/4-s/10=3V_{\rm full}$; every repeated three-edge period has one strict clip.

After the last strict clip of an eventually uncut word, every translation block has $|D|\le W$. Thus the two-$P$ candidate is impossible at any phase. All remaining completed-block rates are at most $9s/40$ by the same count bounds, and a final translation-only block has gain $hD\le hW$, uniformly in its length. A finite initial segment has no effect on limiting upper rate. Conversely, after the same prefix $NN$, repeat $PJPJ$ from $-5/4$. It returns there without a strict clip; its second $P$ meets $+5/4$ exactly, an uncut closed contact. Its gain is $9s/10=4V_{\rm eventually\ uncut}$. This proves both exact values under real physical preparation, rather than replacing the full game by its uncut subproblem. $\square$

### 220.4. Antecedents, exact evidence and scope

The game and question are `literature-attested`: Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4/(6) and Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1), retaining their authorship and CC BY 4.0 attribution. These additions are `repo-derived`. The six antecedent volumes match the §219 pin byte-for-byte. §§27 and 63–65 supply rotation, the baseline and exact two-matrix values; §63 already uses a positive-witness duration cutoff, and §97 supplies clipping/cycle bounds. §§184–187 already give displacement/debit block bounds, exact values and full-versus-uncut separations for the different, asymmetrically guarded matrices (184.1). Corollary 182.3 already decides equality at the optimal orientation-cycle cap. §218 supplies narrow centered membership; §219 supplies its strict-width extension, cap, physical mirror and nonperiodicity mechanisms. The new scope is the sharp common-strip count allowance, actual singleton reaches and all-reward wide formula. No duplicate full formula for this family occurs in these antecedents or the prepared §219; no external priority claim is made.

The author source is `q61-wide-one-vertex-exact-value.txt`, with `q61-wide-exact-replay.py` and `q61-wide-exact-replay-output.txt`. The standard-library replay uses the existing `q61-three-next/replay.py` helpers, checks both raw physical column gains of $PPJ$ and $PJPJ$, and reproduces its saved output byte-for-byte. Preserve these three source artifacts and that helper dependency with the §219 packet. The separate uncut manuscript is not needed or duplicated.

Carrier: `consensus-rnd:sshx`. The supplied proof/replay are the author contribution; this preparation worker separately checked the argument and scoped antecedents. The commissioned same-model fault-finding audit, `q61-wide-value-audit/audit.txt`, returns APPROVE with no blocking defect; its independent literal-matrix checker imports no author code. Preparation also checked exact count, singleton and slope cases. Finite checks corroborate the formulas; the proofs supply the universal claims. This is ordinary mathematics, without Lean/kernel acceptance or frozen coverage; the assembled §220 itself has no further independent audit.

The intended sequential publication is §219 followed by this §220 in the same Continuation V source, preserving every preceding byte and anchor. Existing Requests [#1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930), verified by the §219 preparation receipt, remains the sole supplement target; prospective new locators are `lemma/220.1`, `theorem/220.2` and `proposition/220.3`. Actual atom IDs and accepted revision are supplied only by later native ingestion and protected publication. Arbitrary wide Alice controllers, arbitrary three-matrix/two-state membership, independent third interior translations, unrestricted Q6.1 and Q6.2 remain outside this result. The existing nine-state obstruction of Theorem 22.1 remains intact.

## 追加锚（本行以下为增补区）

## 221. Finite-controller linear and quadratic onset at the centered cap

This append preserves all preceding bytes and claims. Its exact alphabet is the centered physical model of §§218–220; it does not change the order of optimization or the legal native durations. The following theorem separates the new onset law from the inherited closed-cap criterion of §182.

Use the three actual matrices P=Q(p,t_P), N=Q(-q,t_N), J_rho of Theory Continuation V §§218–220, pinned at cfe7c178694016d48d41ba83ce53f87604cfae83. Allow any finite primitive Alice controller, all four Bob transitions, the whole Alice word followed by the whole minimizing Bob response, either start convention, arbitrary free endpoints, and native unit durations. The original problem is Meyerovitch–Young, arXiv:2603.21449v1, Question 6.1. The inputs p,q,R, t_P,t_N belong to K=Q(sqrt(2)), p,q,R>0, and p/q is irrational. Write W=2R, h=(t_P-t_N)/(p+q), lambda=(q t_P+p t_N)/(p+q). Assume 0<|h|<1/2, put s=sign h, and vary the true J reward around rho_c=lambda-W|h|.

**theorem 221.1 (Finite endpoint graph and onset law).** Define a finite directed graph on Alice's vertices. If   a p - b q = s W, a,b nonnegative integers, has no solution, the graph has no edges. If it has a solution, it is unique. Put k=a+b and d_*=k+1. Include one edge v -> w for each actual legal Alice word starting at v with exactly a P and b N letters followed by one J leading to w, where the translations start at phase -s R, end at s R, and stay in [-R,R] without overshoot.

(1) The closed comparison at the one-vertex critical cap is exact. V(rho_c)=lambda if and only if the finite graph has a directed cycle or there are arbitrarily long physically uncut translation-only words from some virtual phase in [-R,R]. The two alternatives are decidable. Otherwise V(rho_c)<lambda with an effective positive K gap.

(2) If the graph has a cycle, then in an effective nonzero interval epsilon>=0, V(rho_c+epsilon)=lambda+epsilon/d_* exactly. If the graph is acyclic, for every epsilon>=0, V(rho_c+epsilon)<=lambda+C epsilon^2 for an effective finite C determined by the actual input. In particular, whenever the cap is attained in the acyclic case, the right derivative is zero. The positive right derivative at an attained cap occurs exactly when the graph has a cycle, and is then exactly 1/d_*.

(3) For W>=p+q, the quadratic scale is attained within the original physical model. For any m>=1 use the directed m-cycle of Alice modes, P and N each advance one position, and J is a loop only at position 0. If the exact solution above exists with m dividing k, the local law is linear as in (2). Otherwise there are 0<c_1<=c_2 and epsilon_0>0 with   c_1 epsilon^2 <= V(rho_c+epsilon)-lambda <= c_2 epsilon^2 for all 0<epsilon<=epsilon_0. At rho<=rho_c both cases have V=lambda. For example p=sqrt(2), q=1, W=3 sqrt(2), h=1/4, lambda=0 have the solution (3,0). The one-vertex controller has the exact local law epsilon/4. The primitive two-vertex controller with the same matrices has a genuine quadratic law. Thus preserving the exact alphabet and field does not preserve the onset exponent when changing legal words.

Equivalently, in the cyclic case, for an effective $\varepsilon_0>0$,

$$
V(\rho_c+\varepsilon)=\lambda+\frac{\varepsilon}{d_*}
\quad(0\le\varepsilon\le\varepsilon_0),
$$

and in the acyclic case $V(\rho_c+\varepsilon)\le\lambda+C\varepsilon^2$ for every $\varepsilon\ge0$.

*Proof.* A. The literal recurrence and initial conditions. In the row convention, P and N have matrix   Q(delta,t)=[[t+delta/2,t+delta/2+R],               [t-delta/2+R,t-delta/2]] with delta=p and -q, respectively. Here t=lambda+h delta. The reflection matrix is [[rho+R,rho],[rho,rho+R]]. Let the incoming Bob score row be (m0+x/2,m0-x/2); write c for clipping to [-R,R]. A translation has   x'=c(x+delta), z=x+delta-x', gain in m0 = lambda+h delta-|z|/2. A reflection has x'=-x and gain rho. The terminal minimum is m0-|x|/2. With compensated increment g+h x-h x', the gain at rho_c is lambda minus the following nonnegative losses:   translation     ell_T=|z|/2-hz,   reflection      ell_J=2|h|(R-s x). At rho_c+epsilon add epsilon to each compensated reflection gain. For each length-n physical word define L as total base loss and j as its number of reflections. The whole-record score is therefore   n lambda + epsilon j-L+O(1). The endpoint term is uniform in the word and in n. Ties z=0 incur zero loss, and every strict clip costs at least (1/2-|h|)|z|.

The score for the same word started at any virtual phase x in the strip differs from the actual free start by at most R/2, because min-plus column minima preserve the componentwise order bounds of rows. This compares whole legal words and uses no restart of Bob. For fixed Bob start the same-column cost change on replacing only the first edge of a minimizing free-start walk gives the uniform bound of §219, since Bob is complete. A fixed Alice start uses a fixed legal connector to the chosen start vertex, changing the bounded incoming normalized row and adding fixed duration and cost. These facts transfer all rates. For completeness the optimized rate exists. If A_n is the free-start maximum, choose one maximizing length-n word and return to its initial Alice vertex with a fixed length-M connector, where primitivity supplies a common M. Minimum Bob score of any concatenated word is at least the sum of free-start block minima. Connector and unfinished terminal block costs are bounded linearly by their lengths using finite matrix entries. Repeating this construction at every long horizon gives liminf A_N/N >= (A_n-O(M))/(n+M). Let n approach the limsup along a subsequence. The reverse inequality follows by definition. A bounded initial connector and the above row comparison yield the same limit for prescribed starts.

B. Characterization of cap equality. With epsilon=0, V<=lambda by nonnegative loss. At zero loss a translation is uncut; a reflection starts at sR and resets the physical phase to -sR. Any two consecutive zero-loss reflections require an exact translation displacement sW. Irrationality makes the nonnegative count pair unique, since two pairs would give a rational p/q or identical counts. Over K one solves the two rational equations for a,b and checks nonnegative integrality. Exact guard checks for finitely many corresponding controller words construct the graph as stated. A graph cycle gives a repeatable physical word of zero loss started at phase -sR. Arbitrarily long uncut translation words yield an infinite zero-loss path by compactness of the phase interval and a diagonal choice of finite edge prefixes. Either carries rate lambda for the true start by Part A.

Conversely, if there is no zero-loss path of infinite length from any vertex and virtual phase, compactness gives a length M with no zero-loss word. There are finitely many length-M legal words, and each has a continuous total loss function on the closed strip. Its minimum is strictly positive. Dividing a long word into M-blocks shows V<lambda. The rational piecewise-affine formulas make the minima exactly computable in K, and direct enumeration of lengths terminates in this strict branch. An infinite zero-loss path has either a translation tail or infinitely many reflections. In the latter case the graph contains every consecutive-reflection arc of the path and hence a cycle. The translation-only alternative is decidable by Continuation I Corollary 63.2. Its uncut-mortality test uses a finite set of track relations and applies to an arbitrary finite controller with some edges absent, since no primitivity of the translation-only subgraph is used in its proof. Equivalently the same zero-loss path question can be decided directly by Continuation III Theorem 182.1. The new assertions below concern the value response after the cap, beyond that earlier closed equality result.

C. A bound on loss per excursion. For every pair of consecutive reflections let u and v be their incoming phases, D=ap-bq the actual translation displacement between them, and d=a+b+1 the physical time from immediately after the first through the second reflection. There are no other reflections there. Telescoping the physical phases gives D=u+v+sum z, where z are actual signed overshoots. Let B be the sum of both endpoint reflection losses and all intervening translation losses. Then   |D-sW| <= (R-su)+(R-sv)+sum |z|,   B >= kappa |D-sW|, kappa=min(2|h|,1/2-|h|)>0. For any long word the sum of B over all consecutive-reflection pairs is at most twice its total loss L. Their durations sum to at most n.

Choose a positive integer Q clearing the coefficients of p,q,W into Z[sqrt(2)], and denote the conjugation in K by a prime. Let C_0=max(|p'|,|q'|)+|W'|>0. If D differs from sW, the algebraic integer Q(D-sW) has nonzero integer norm. Its conjugate has absolute value at most Q C_0 d. Thus   |D-sW| >= 1/(Q^2 C_0 d),  B >= tau/d,   tau=kappa/(Q^2 C_0). This uses only the actual signed displacement and keeps all clipping losses.

D. The two value bounds. If the graph has a cycle, the same zero-loss cycle at rho_c+epsilon has one reflection per d_* and rate lambda+epsilon/d_*. For the upper bound, let S be the number of consecutive-reflection pairs with d<d_*. Their displacements differ from sW by uniqueness, so L>=tau S/[2(d_*-1)]. All other complete excursions have length at least d_*, whence j<=n/d_*+1+S. For 0<=epsilon<=tau/[2(d_*-1)] it follows that   epsilon j-L <= epsilon(n/d_*+1). Here d_*-1>=1 because W>0. Dividing by n yields the exact affine law, including the right endpoint of this effective interval.

If the graph is acyclic, classify a consecutive-reflection pair as good when its actual Alice letters form a listed arc with the given start and end vertices. Otherwise call it bad. All nonresonant bad arcs obey B>=tau/d. If exact counts exist, there are also finitely many legal resonant words whose translations do not realize a listed arc. For any such word, vary the incoming phase at its first reflection over the closed strip. Zero B would force u=v=sR and no overshoots, which would give the missing arc. Consequently its continuous piecewise-affine B has a strictly positive exactly computable minimum. By taking tau_* as the minimum of tau and d_* times these positive minima, all bad arcs have B>=tau_*/d. In this minimization only legal first J edges followed by the tested word need be considered. If the set is empty use tau_*=tau.

Let m_0 be the number of Alice vertices and b the number of bad pairs. Good runs have length at most m_0-1 since an acyclic graph has no closed walk. Therefore j<=m_0(b+1). By Cauchy–Schwarz and the bound on duration, L>=tau_* b^2/(2n), with the zero-bad case interpreted as zero. Consequently   epsilon j-L <= epsilon m_0 + n m_0^2 epsilon^2/(2 tau_*). After division by n this proves the quadratic upper bound, with C=m_0^2/(2 tau_*). If the cap is attained, monotonicity in rho gives a lower bound lambda for epsilon>=0, proving the zero derivative.

E. Physical attaining paths for the constrained controllers. The directed m-cycle with both translation labels on every link and a J loop only at 0 is primitive (the J loop breaks its period). Any translation word is legal from every mode, independently of its P/N ordering. An irrational uncut rotation in a subinterval of length p+q gives a translation-only rate lambda when W>=p+q, also for the actual free start by Part A. Together with the cap this gives V=lambda for all rho<=rho_c. A resonant arc from position 0 can use its translations if and only if m divides its length k. Its order can be chosen uncut from -sR: for s=+ use -R, and while both types remain at least one is enabled because W>=p+q. When one is exhausted the rest move monotonically to the prescribed endpoint within the strip. For s=- reflect the coordinates and exchange the roles of the steps. Thus exactly the divisible resonance gives the graph cycle.

For the quadratic lower bound use legal counts that are both multiples of m. Given sufficiently large integer N one can find a,b>=0 of that form, k=a+b<=C' N, and   0<=W-s(ap-bq)<=C''/N. For s=+ this follows by applying the convergent-denominator grid bound to alpha=p/q and target W/(m q). In any block of N consecutive nonnegative indices, the fractional parts of multiples of alpha have maximum circular gap O(1/N). Indeed take the largest convergent denominator q_i<=N. Over q_i consecutive steps the points lie within 1/q_i of a translated q_i-point regular grid. Irrational quadratic alpha has bounded partial quotients, so q_i is bounded below by a fixed multiple of N. Thus a point immediately below the target modulo one is within O(1/N). Use indices a/m in [N,2N], and choose b/m to lift the approximation to the target interval from below. This integer is nonnegative for large N and bounded by O(N). For s=- apply the same argument to q/p and exchange a and b. Constants may be obtained effectively from the periodic continued fractions.

Order these translations inside the strip starting at -sR by the same rule as above, allowing any displacement of sign s and magnitude at most W. Let u be the resulting translation word ending at x1. Then the genuine period u J reverse(u) J returns to -sR. Every intermediate phase of the reversed segment is the negative of the corresponding earlier phase, in reverse order, because each translation is taken with its same letter. Both uses of J occur at vertex 0 since k is a multiple of m. Both translation blocks have true gain k lambda+h D. Each block followed by J therefore has excess over lambda times duration equal to epsilon-|h|(W-sD). Choose N of order 1/epsilon sufficiently large that |h| C''/N<=epsilon/2. The true periodic word has rate at least lambda+epsilon/[2(C'N+1)], which is at least lambda+c_1 epsilon^2. Part A compares its literal offline payoff against the actual starts. Together with D this is the matching two-sided order. In the example p=sqrt(2), q=1, W=3sqrt(2), k=3, so m=1 has the positive linear coefficient and m=2 has the quadratic law under exactly the same matrices. $\square$

## 222. Complete exact values for primitive congruence controllers

This extends the same physical matrices and true offline score in §221, and keeps the original primitive directed m-cycle controller P,N advancing one mode and J a loop only at mode zero. Now take every real reward t_P,t_N,rho and any p,q,R>0 with p/q irrational and W=2R>=p+q. For membership and the exact algorithm use represented data in K=Q(sqrt(2)). Put L=p+q, h=(t_P-t_N)/L, lambda=(q t_P+p t_N)/L, and mu=max(lambda,t_P-p/2,t_N-q/2).

**theorem 222.1 (All-reward congruence formula and exact closed thresholds).** The optimized asymptotic value is   V = mu + max(0, sup { F(a,b)/(a+b+1) :                         a,b are nonnegative integers, m divides a+b }), where k=a+b, D=ap-bq and   F(a,b)=k(lambda-mu)+h D-(|D|-W)_+/2+rho-mu. Over represented K inputs a terminating finite algorithm outputs V in K and decides every exact closed threshold. If V>mu an eventually periodic native Alice word achieves the rate, with either player's start prescribed or free. The algorithm works throughout the small quadratic regime proved in §221, including closed equality of the value with a specified field threshold.

In mathematical notation, with $(u)_+=\max(u,0)$,

$$
\begin{aligned}
F(a,b)&=(a+b)(\lambda-\mu)+h(ap-bq)-\tfrac12(|ap-bq|-W)_++\rho-\mu,\\
V&=\mu+\max\left\{0,\sup_{\substack{a,b\in\mathbb Z_{\ge0}\\m\mid a+b}}\frac{F(a,b)}{a+b+1}\right\}.
\end{aligned}
$$

*Proof.* Use the literal two-state recurrence of §221 with no restriction on h. A translation block of counts a,b has total center gain k lambda+h D-(1/2) sum |z_i|, where z_i are its signed physical overshoots. Summing signed phase changes gives D=x_end-x_start+sum z_i. The strip diameter W therefore forces sum |z_i|>=(|D|-W)_+. Every complete interval from just after one J through the next J has k a multiple of m, since each translation advances the mode and both J letters are legal only at mode zero. The completed interval's weight is bounded by (k+1)mu+F(a,b).

For every pair of allowed counts this weight can be attained as the mean rate of an actual legal periodic word. First suppose |D|<=W. Start virtually at -R for D>=0 and at +R for D<0. While both letter types remain, at least one can move uncut because W>=p+q. Once one is exhausted, the rest lie between the current and final phases, both in the strip, and therefore move uncut. If u is the resulting word, u J reverse(u) J returns to its initial phase with exactly the required gain in each half. It returns mode zero at both J uses by the length congruence. Reflection takes each intermediate phase of the reverse segment to the negative of its corresponding forward phase, so actual guards hold and endpoint contacts remain ties.

If D>W, start virtually at -R. While both letter types remain, always take an enabled uncut step. P cannot be the first type to run out with an N remaining, since the predicted uncut final phase would then be no greater than the current point, whereas D forces it above +R. Once N is exhausted, use all remaining P, leaving the actual phase at +R and accruing only nonnegative overshoots of total D-W. Follow with J, returning to -R. This u J is a native period from mode zero and has the asserted debit exactly. If D<-W reflect the phase and exchange the step roles. For each period, use its own virtual initial finite score row with center zero to compute its rate. The comparison to the true zero row is uniformly bounded in the number of periods by min-plus nonexpansivity. The actual score from the prescribed Alice vertex can first reach mode zero with a bounded legal connector, and the fixed-versus-free Bob start comparison is also bounded wordwise. Thus the same legal ultimately periodic word attains the rate in the literal game, including both terminal minima.

For translation-only words the baseline lambda is attained by an uncut rotation over a band of length L inside the strip. Every P/N word is legal on the congruence controller. Constant P and constant N eventually saturate at the corresponding endpoints and attain the other two rates t_P-p/2 and t_N-q/2, with all strict overshoots paid. This gives the lower bound mu as well as every allowed F rate.

For an upper bound and exact algorithm, let   M=rho-mu+|h|W   if |h|<=1/2,   M=rho-mu+W/2    if |h|>1/2. Then F(a,b)<=M for all counts including those whose total is not divisible by m. For |h|<=1/2 we have mu=lambda and maximize hD-(|D|-W)_+/2 over real D to get |h|W. For h>1/2 put c=h-1/2. Then mu=lambda+cp and   F(a,b)=rho-mu-c L b+(D-(|D|-W)_+)/2 <=rho-mu+W/2. Equality occurs for b=0 and ap>=W, including a divisible by m. For h<-1/2 reflect the signed displacement and exchange p,q and a,b. Thus every translation-only block, including the first one before a reflection and the final one, has excess over k mu bounded by max(0,M-rho+mu). The first reflection if present adds at most a constant to that excess. All other completed intervals use the length congruence and the proposed value bound. The terminal correction is bounded. These give the full upper bound at every horizon up to O(1), and the previous lower bounds attain the rate with bounded prefix and unfinished tail, proving the formula.

There is a positive F on admissible counts exactly when M>0. For |h|>1/2 this follows from the explicit one-letter-type counts just used. When |h|<=1/2 and h=0 take a=b=0. In the remaining case the displacements of nonnegative a,b each divisible by m are dense in R. This follows from irrational multiples of p/q modulo one and arbitrarily large nonnegative indices, adjusting b to hit a bounded interval. Approach the favorable endpoint inside the strip, where the exponent expression hD approaches |h|W. Thus a strictly positive admissible F exists whenever M>0. If M<=0 output mu exactly. If M>0 enumerate nonnegative counts of admissible total until a witnessed r_0=F/(k+1)>0 appears. Every k+1>M/r_0 is strictly worse than the witness. Evaluate all remaining counts exactly and return mu plus the maximum. Every operation is field arithmetic or a closed order comparison. This also gives a physical attaining period in the strict branch.

For p=sqrt(2), q=1, W=3 sqrt(2), h=1/4, lambda=0, m=2, and epsilon=rho-rho_c>0, the exact formula compares only even k. In the m=1 controller the exact endpoint counts (3,0) make the onset linear. Thus the same finite alphabet has two different exact value functions through the critical reward when the primitive legal word constraint changes. $\square$

## 223. Q6.1 provenance, independent audits, replay and boundary

Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1), own the original question and game (CC BY 4.0). The latest live version checked for this work remains v1. This append is `repo-derived`; it makes no external priority claim. The baseline is Theory commit `cfe7c178694016d48d41ba83ce53f87604cfae83`.

Continuation III §182 already owns general equality at the optimal orientation-cycle cap, and Continuation I §63.2 owns translation-only mortality. Continuation V §§218–220 supply the centered recurrence, literal whole-word comparisons, physical mirror construction, sharp clipping allowance and the independent-loop one-vertex exact formula. The new assertions are the finite endpoint criterion and exact linear response for an arbitrary finite primitive controller, the effective acyclic quadratic upper bound, its matching primitive congruence example, and complete all-reward exact values for the congruence controllers. Neither the old cap equality nor the old one-vertex count ordering is claimed as new.

The author arguments are `proof.txt` and `congruence-exact.txt`. The independent Codex CLI audits `audit.txt` and `exact-audit.txt` examine the onset and all-reward arguments separately. Both completed terminal audits returned APPROVE with no mathematical repair required, for the unchanged draft hashes. They independently check literal min-plus scoring, overshoots and guard contacts, controller legality, starts, exact norms or cutoffs, and the scope of the prior results. Preparation corrected a sign in its separate finite free-start discrepancy assertion and reran it successfully; this did not change either proof. These finite audits corroborate ordinary mathematical proofs and confer no Lean or official acceptance.

The portable exact replay is `replay/q61-centered-onset/replay.py`; run `python3 -B replay/q61-centered-onset/replay.py` from the Theory repository. It imports the existing accepted `q61-width-cap-219/q61-three-next/replay.py` arithmetic, without duplicating field operations. It enumerates the duration-congruence formula with a strict positive witness and retains the finite cutoff boundary, checks exact small-reward values for modes 1 and 2, controller legality, raw min-plus column gains of native periods, and the bounded free-start discrepancy. Its saved `replay-result.json` is corroborating finite evidence; the proofs establish the universal assertions.

The physical model retains all four Bob transitions, Alice's whole word before Bob's minimizing response, either player's prescribed or free start, arbitrary free endpoints, and unit native durations. The all-reward theorem includes the small quadratic regime and exact equality to a represented field threshold. No unrestricted Q6.1 algorithm, arbitrary-controller all-reward formula, Lean/kernel validation or frozen coverage is claimed. No Petz or Wu result is part of this append. Requests #1930 remains the formalization supplement target, with these native quantifiers unchanged.

## 追加锚（本行以下为增补区）

## 224. Exact centered values on post-reflection length-cycle controllers

This batch appends to Theory pin `27670b791901b9399bd7304529419775ffc4e8d9`, preserving §§218–223 and every preceding byte. It extends the congruence-controller result of §222 using cycles in separate directed length graphs; no reverse translation arc or reversed controller path is assumed.

Use the literal centered matrices P=Q(p,t_P), N=Q(-q,t_N), J=J_rho of
Theory Continuation V §§218–222. Let Bob have the complete two-state
graph, p,q,R>0, W=2R>=L=p+q and p/q irrational. Alice has a finite
primitive directed multigraph with at least one J edge. All rewards
are real. For the algorithm all matrix parameters are represented in
K=Q(sqrt(2)). We keep original unit durations, the whole-word offline
Bob minimum, free terminal vertices, and independently prescribed or
free initial vertices.

Assume that on each ordered pair of Alice vertices either both
translation labels P,N occur or neither occurs. This defines a
directed graph T of translation steps. Let S be the set of vertices
that are targets of physical J edges. For u,v in S let A_uv contain
exactly the integers k>=0 for which there is a length-k T walk from u
to the source of a J edge terminating at v. For each k let G_k be the directed graph on S with u->v
when k belongs to A_uv. Assume that every nonempty G_k contains a
directed cycle. In particular, the sufficient reciprocity condition
A_uv=A_vu for all u,v implies this hypothesis. Neither the translation
skeleton nor the original J edges need be symmetric.


The physical matrices, with the row convention and native unit duration, are

$$
Q(d,t)=\begin{pmatrix}t+d/2&t+d/2+R\\t-d/2+R&t-d/2\end{pmatrix},\qquad
J_\rho=\begin{pmatrix}\rho+R&\rho\\\rho&\rho+R\end{pmatrix}.
$$

All four Bob transitions, both loops, and free terminal vertices are retained. Alice chooses the whole legal word before Bob minimizes over his whole response; block calculations never restart Bob. Labels are interchangeable on each directed translation arc, not on reverse arcs.

**theorem 224.1 (Length-cycle exact value, physical attainment and starts).** Write A=union_{u,v in S} A_uv and define
  lambda=(q t_P+p t_N)/L,   h=(t_P-t_N)/L,
  mu=max(lambda,t_P-p/2,t_N-q/2).
For a,b>=0 integers, k=a+b, D=ap-bq, put
  B(a,b)=k lambda+hD-(|D|-W)_+/2+rho.
If T has a directed cycle, the exact value is
  V=max(mu, sup_{a+b in A} B(a,b)/(a+b+1)).
If T is acyclic, the exact value is
  V=max_{a+b in A} B(a,b)/(a+b+1).
All these values belong to K for data in K, and a terminating
algorithm decides all closed K thresholds. It decides the cycle hypothesis itself by finite operations. If the answer is
above mu in the cyclic case, or always in the acyclic case, a legal
eventually periodic Alice word attains the stated rate in the
original game. The acyclic case can have V<mu.

*Proof.* 1. Relation of physical scores and virtual starts. For a finite Bob
row (m+x/2,m-x/2) with x in I=[-R,R], a translation with increment d in {p,-q} takes
x to clip_I(x+d), I=[-R,R], and adds lambda+h d-|z|/2 to m, where
z=x+d-clip_I(x+d). Reflection takes x to -x and adds rho. The actual
free-terminal score is m-|x|/2. These are the literal min-plus column
minima in (219.2), with overshoot telescoping as in (220.3). In particular closed contact has z=0.

The update by an arbitrary fixed legal word is 1-Lipschitz in the
sup norm on the finite Bob rows: apply monotonicity and common
scalar translation to the two componentwise bounds on those rows.
Thus any fixed virtual strip row with center zero differs from the
true free-start score over that word by at most R/2. For prescribed
Bob start, replace only the first edge of a free-start minimizing Bob
walk by the edge from the prescribed vertex to the same destination.
All such edges are legal. Completeness and bounded entries give the
word-uniform bound in (219.4); the reverse inequality uses minimization
over more free starts. A prescribed Alice start connects to the
desired vertex by a fixed legal prefix. The finite row after that
prefix differs from any fixed virtual strip row by a bounded amount,
and min-plus nonexpansivity propagates it across every horizon. These
comparisons transfer every constructed limiting rate to actual starts
and preserve the whole-word order.

2. Upper bound and exact realization of a block rate. In every
actual interval from just after a J through the next J, k translation
steps have a count pair as above and u,v are post-J vertices with
k in A_uv. The block score is at most B(a,b) because its absolute
overshoot sum is at least (|D|-W)_+. Indeed telescoping the phase
increments gives sum z =D-(x_final-x_initial), where x_final is the phase after the translations and before the trailing J; both phases lie in I.
This upper bound includes all strict clips and all guard equalities.

Fix any admissible k,a,b. Choose a directed cycle of G_k and realize
each arc by its own length-k translation skeleton followed by its
particular physical J. At every position of each skeleton both labels
are available. Use the following orders. If |D|<=W, start at -R for D>=0 and +R for D<0. Choose an
enabled uncut step while both types remain. Such a step exists since
[-R,R-p] and [q-R,R] cover I. Once one type remains, its trajectory is
monotone between the current point and the predetermined final point
in I. This gives an uncut word w of displacement D. Reflection at
the actual end takes its phase to the negative of the last translation
phase. On the next arc label its skeleton with w in reverse order,
retaining the letters themselves. Its intermediate phases are the
negatives of the forward phases in reverse order. The second J
returns to the virtual initial phase. Use these two label orders
alternately along the controller cycle, traversing the cycle twice if
its length is odd. Both phase and Alice vertex close. Every block has
gain B(a,b), including k=0 and |D|=W, so the resulting physical
period realizes B(a,b)/(k+1).

If D>W start at -R and choose an enabled uncut letter while both
types remain. The positive letters cannot be exhausted before the
negative ones, because otherwise the predicted final unclipped phase
would be no larger than the current phase, although it lies above +R.
After the last negative letter use all remaining positives with their
actual clipping. The output is +R and all overshoots have nonnegative
sign with sum D-W. J returns to -R. Give every arc of the controller cycle that same
letter order and repeat the same phase cycle. Each block again has gain B(a,b). If D<-W, apply the same
argument after reflecting the coordinates and exchanging positive and
negative steps. Thus the legal controller period always realizes the
claimed score from the virtual start. The comparison in part 1 proves
its limiting rate from the actual start. An arbitrary unfinished
period prefix costs a bounded amount, hence the attaining lower bound
applies at every sufficiently large horizon.

3. First and last blocks. If T is acyclic, every translation-only
stretch has length at most the number of vertices minus one, and the
same holds for first and final translation stretches. Every
sufficiently long word includes J. So up to a uniform bounded initial
and final contribution, its gain is at most the proposed maximum times
its duration. The tuple of a legal period constructed in part 2 yields
the corresponding rate. The set A is nonempty: strong connectivity
of the full controller and the existence of a J edge give a directed
cycle containing a J edge and hence some consecutive-J interval,
possibly between repetitions.

If T has a cycle, follow that translation skeleton indefinitely and
assign the labels by the ordinary uncut rotation on a band of width
L, or alternatively use all P or all N. These three constructions
give the limiting rates lambda, t_P-p/2, and t_N-q/2 by telescoping
phase displacement or literal endpoint saturation. They give the
lower bound mu. Every translation-only block, including possibly
unbounded first and last blocks, has excess over k mu bounded by
the following constant C:
  C=|h|W if |h|<=1/2, and C=W/2 otherwise.
Indeed if |h|<=1/2 then mu=lambda and
hD-(|D|-W)_+/2<=|h|W. If h>1/2, set c=h-1/2; then
mu=lambda+cp and
  k(lambda-mu)+hD-(|D|-W)_+/2
   = -cLb+(D-(|D|-W)_+)/2 <= W/2.
The h<-1/2 case follows by reflecting D and exchanging p,q,a,b.
Adding the first J when present costs only a constant. Every later
complete block uses its B rate. The free-terminal correction is
bounded, so at every horizon the upper bound is the displayed candidate
value times the duration plus a constant. Together with the lower
rates it proves existence and the formula.

 $\square$

## 225. Effective length languages and exact closed field comparisons

**theorem 225.1 (Terminating length-cycle test and exact algorithm).** For the finite primitive interchangeable-label controller and irrational-ratio wide centered matrices of §224, the length-cycle hypothesis is decidable. When it holds, the cyclic and acyclic values in Theorem 224.1 are computable in represented $K=\mathbb Q(\sqrt2)$, including all closed threshold equalities. In the cyclic case define $C=|h|W$ if $|h|\le1/2$ and $C=W/2$ otherwise, and $M=\rho-\mu+C$. Return $\mu$ if $M\le0$. If $M>0$, a positive admissible excess witness $r$ exists; evaluate exactly every admissible count pair with $k+1\le M/r$ and return the best rate. Equality at the cutoff is retained. In the acyclic case enumerate the finite language directly.

*Proof.* 4. Terminating algorithm with closed comparisons. Let M_T be the
Boolean adjacency matrix of T. The sequence of Boolean powers
M_T^k, starting at the identity, is eventually periodic: there
are finitely many Boolean matrices and the next power is a
deterministic function of the current one. Enumeration through the
first repetition gives exact simultaneous eventual length languages,
including length zero. Composition with the Boolean J adjacency gives
the A_uv. This computes A exactly and tests the cycle condition on every distinct G_k. In the
acyclic case enumerate the finite A and its count pairs.

In the cyclic case A is unbounded. To see this, start right after a
physical J, reach a T cycle through the strongly connected controller,
and take the suffix of the path after its last J on the way to the
cycle. From the cycle reach the source of some J and take the prefix
through its first J. Insert arbitrarily many turns around the T cycle.
This produces a genuine consecutive-J interval of unbounded length.
Thus A contains an infinite arithmetic progression by the Boolean
calculation. Let
  M = rho-mu+C.
Every B(a,b)-(k+1)mu is at most M by part 3. If M<=0, return mu,
including at equality. If M>0 a strict witness always exists in A.
For |h|<=1/2 and h nonzero, in an infinite progression of admissible
k, the values (-kq) modulo L are dense, since q/L is irrational.
Choose a large such k and an integer a with aL-kq arbitrarily close to
the maximizing endpoint sign(h)W from within the strip. The chosen a
is in [0,k] for large k, as q/L is strictly between zero and one
and the target displacement is bounded. Thus the numerator approaches
M and can be made positive. If h=0 use the same density in the strip.
If h>1/2 choose all P for large admissible k; the formula in part 3
then makes the numerator exactly M once kp>=W. If h<-1/2 choose all N.

Enumerate admissible k and counts until a witnessed positive excess
rate r is found. Every k+1 > M/r is strictly worse than this witness,
so finite exact enumeration finishes. Over represented K, every
operation uses field arithmetic and exact comparison, including
contact, the integer cutoff comparison and equality to a closed
threshold. No unverified exhaustive search for a strict witness
is used.

 $\square$

## 226. Directed examples and the strict duration-union obstruction

**proposition 226.1 (Cycles without reverse edges and a strict physical separator).** The length-cycle condition includes directed controllers without reciprocity. It allows acyclic translation skeletons with value below $\mu$. Without that condition, the union of admissible durations can predict $1/2$ when the actual physical value is $1/3$, even for a primitive controller and the same centered matrices.

*Proof.* A controller with one J loop at one vertex of a strongly connected
interchangeable-label translation graph automatically satisfies the
cycle hypothesis. The prior primitive m-cycle with its single J loop
recovers the same duration congruence. For a multi-site example take a
directed four-cycle, P,N on each link, and J edges 0->2 and 2->0. Then
A_00=A_22 are lengths 2 mod 4 and A_02=A_20 are 0 mod 4, so A is all even
lengths. The controller is primitive because it is strongly connected
and has cycles of lengths 4 and 3. To see that reciprocity is unnecessary,
use a directed three-cycle with P,N and J on every link, and one
additional J loop at vertex zero. Each G_k has the shift k+1 modulo
three as a permutation subgraph, but G_0 has 0->1 and lacks 1->0.
The additional loop makes the controller primitive.

A physical acyclic example has vertices 0,1, translations only 0->1,
and J edges 1->0,0->0. Here A={0,1}. For p=sqrt(2), q=1, W=5/2,
t_P=t_N=1 and rho=0, the formula gives V=1/2 while mu=1.

The cycle hypothesis cannot simply be omitted. Use vertices 0,1,2,
translations only 1->2, and J edges 0->1,2->0,0->0, with the same
numerical parameters. It is primitive and its A is still {0,1}.
G_1 contains only 1->0 and has no cycle. The length-union maximum is
1/2, but the actual value is 1/3. Between translation steps there must
be at least two J steps, and each translation gains at most one, so
the upper bound follows. For equality use the path 1->2->0->1
repeatedly, choosing the next translation step by the uncut rotation
in a band of width L. The two J steps act as the identity on the
phase, each with reward zero. Every three steps then gain one and
the terminal correction stays bounded. The physical start
comparisons apply.

 $\square$

## 227. Attribution, portable exact evidence and limits

Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, Question 6.1 and §4/(6)](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1), supply the original offline game and question, with their authorship and CC BY 4.0 attribution retained. The latest live arXiv record checked for this append remains v1. These new claims are `repo-derived`, without an external priority claim.

Continuation V §§218–220 supply centered field membership, the literal min-plus recurrence and free/prescribed-start comparisons, translation baselines, sharp count allowance, physical mirror and strict clipping construction. §§221–223 supply the finite-controller onset analysis, directed congruence-cycle formula and its audit/provenance; §222 in particular already handles a directed m-cycle and one J loop. The new assertion is the decidable directed-cycle condition on every nonempty separate post-J length graph, and the resulting all-reward exact formula for both bounded and unbounded length languages. The strict $1/3$ versus $1/2$ example shows why their union alone is insufficient. No inherited block-ordering or congruence result is claimed as new.

The supplied author argument is `proof.txt`, preserved byte-for-byte in `replay/q61-length-cycles/`. The independent Codex CLI audit reached terminal APPROVE with no blocking mathematical defect before publication. Its three nonblocking clarifications are incorporated here: the recurrence is stated on the strip, the final translation phase precedes the trailing J, and the recurrence citation is (219.2), with (220.3) for telescoping. The supplied proof remains unchanged. The terminal verdict and essential exact evidence are preserved in that packet. The publication preparation separately checks the argument and portable replay; these checks corroborate the mathematical proof and confer no Lean/kernel acceptance or frozen coverage.

Run `python3 -B replay/q61-length-cycles/replay.py` from the Theory checkout. This compact exact replay reuses the accepted rational-pair arithmetic and literal matrices in `replay/q61-width-cap-219/q61-three-next/replay.py`; it tests every distinct Boolean length graph of the stated fixtures, including length zero, the directed nonreciprocal example, the acyclic language and the failing duration-union controller. It also checks literal whole-word free-terminal finite scores and the bounded start discrepancy. The independent audit evidence checks additional physical periods and clips. Finite replay is evidence for examples; the proofs establish the universal quantifiers and termination.

Requests [#1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930) remains the sole formalization supplement target, with native whole-word quantifiers and unit durations unchanged. New targets are `theorem/224.1`, `theorem/225.1` and `proposition/226.1`; actual atom IDs and accepted revision are supplied by native ingestion and protected publication. All remain ordinary mathematical claims pending formalization. Arbitrary controllers without the length-cycle hypothesis and unrestricted Q6.1 remain open; no unrestricted Q6.1 solution, Q6.2 result, periodic attainment at $V=\mu$, or worldwide priority is claimed.

## 追加锚（本行以下为增补区）

## 228. Quadratic onset and every maximizing duration at a nonresonant cap

This appendix extends #1289 §§224–227, using the algebraic-norm and one-sided continued-fraction mechanisms of §221 and the effective length languages and exact cutoff of §225. It appends a quantitative consequence without changing any earlier statement.

**theorem 228.1 (Matching quadratic onset and all optimal count-block durations).** Fix the literal centered matrices and offline game of §224: Bob's complete two-state graph, free terminal vertices, original unit durations, and independently prescribed or free initial Alice and Bob vertices. Let $p,q,R>0$, $L=p+q$, $W=2R\ge L$, and $p/q$ irrational. Let Alice's controller be a finite primitive directed multigraph with $n$ vertices and at least one physical $J$ edge. On each ordered pair of vertices assume that either both translation labels $P,N$ occur or neither occurs; let $T$ be their directed translation graph, and assume that $T$ contains a directed cycle. Let $S$ be the targets of physical $J$ edges, let $A_{uv}$ consist of the integers $k\ge0$ admitting a length-$k$ $T$ walk from $u\in S$ to the source of a physical $J$ ending at $v\in S$, and put $A=\bigcup_{u,v\in S}A_{uv}$. For every $k\ge0$ assume that the graph $G_k$ on $S$, with $u\to v$ exactly when $k\in A_{uv}$, is either empty or contains a directed cycle.

Take represented $p,q,W\in K=\mathbb Q(\sqrt2)$ and fixed real translation rewards $t_P,t_N$. Define

$$
\lambda=\frac{qt_P+pt_N}{L},\qquad h=\frac{t_P-t_N}{L},\qquad
0<|h|<\frac12,\qquad s=\operatorname{sign}(h),\qquad
\rho_c=\lambda-|h|W.
$$

Assume admissible nonresonance: for every pair of nonnegative integers $a,b$ with $a+b\in A$, one has $ap-bq\ne sW$. There exist positive constants $c_V,C_V,c_t,C_t,\epsilon_0$, depending only on these fixed data, such that for every real $0<\epsilon\le\epsilon_0$, with only the reflection reward varied to $\rho=\rho_c+\epsilon$,

$$
c_V\epsilon^2\le V(\rho_c+\epsilon)-\lambda\le C_V\epsilon^2.
$$

The count supremum in Theorem 224.1 is attained. For every maximizing count pair $(a,b)$, including every tie, its block duration $t=a+b+1$ satisfies

$$
\frac{c_t}{\epsilon}\le t\le\frac{C_t}{\epsilon}.
$$

Here a maximizing pair means $a,b\in\mathbb Z_{\ge0}$, $a+b\in A$, and $B(a,b)/(a+b+1)=V(\rho_c+\epsilon)$. In particular the least optimal duration encountered in increasing admissible-length order has order $\Theta(1/\epsilon)$. For each such pair an attaining controller period can be chosen of duration at most $2nt$. The constants are effective from the represented field data and represented rewards when $t_P,t_N\in K$; with general fixed real rewards the existence assertions remain valid, without asserting an algorithm on arbitrary real inputs.

*Proof.* Write $k=a+b$, $t=k+1$, $D=ap-bq=aL-kq$, and

$$
\ell(D)=|h|W-hD+\frac{(|D|-W)_+}{2},\qquad
\alpha=\min\left(|h|,\frac12-|h|\right)>0.
$$

Since $t_P=\lambda+hp$ and $t_N=\lambda-hq$, the baseline $\mu$ of §224 equals $\lambda$. The exact physical block allowance, retaining all strict clips, gives

$$
B(a,b)-(k+1)\lambda=\epsilon-\ell(D),\qquad
V-\lambda=\max\left(0,\sup_{a+b\in A}\frac{\epsilon-\ell(ap-bq)}{a+b+1}\right).
$$

The cyclic translation construction attains the baseline; in particular $V=\lambda$ for $\rho\le\rho_c$. For $h>0$ the loss slopes on the intervals cut by $-W,W$ are $-(h+1/2),-h,1/2-h$, and its unique zero is $W$. Reflection handles $h<0$. Consequently, for every real $D$,

$$
\ell(D)\ge\alpha|D-sW|\ge0.
$$

Choose a positive integer $Q$ clearing the coefficients of $p,q,W$ into $\mathbb Z[\sqrt2]$, and use a prime for Galois conjugation. Put $C_0=\max(|p'|,|q'|)+|W'|>0$. For every admissible pair, $z=Q(D-sW)$ is nonzero by nonresonance, so its algebraic norm is a nonzero integer. Since

$$
|z'|\le Q\bigl(a|p'|+b|q'|+|W'|\bigr)\le QC_0t,
$$

we obtain, including for $k=0$ when admitted,

$$
|D-sW|\ge\frac1{Q^2C_0t},\qquad
\ell(D)\ge\frac{c_0}{t},\qquad c_0=\frac{\alpha}{Q^2C_0}>0.
$$

A positive count excess therefore requires $t>c_0/\epsilon$, and every count rate obeys

$$
\frac{\epsilon-\ell(D)}t\le\frac\epsilon t-\frac{c_0}{t^2}
\le\frac{\epsilon^2}{4c_0}.
$$

This proves the quadratic upper bound and the lower duration bound once positivity is established.

The Boolean powers of the translation adjacency matrix form a finite deterministic eventually periodic sequence. Composing them with the physical $J$ adjacency computes all $A_{uv}$ and $A$, as in §225. The language $A$ is unbounded: start after a physical $J$, reach a $T$ cycle through the strongly connected controller, and retain the suffix after the last $J$ on that path. Leave the cycle along a path through its first subsequent $J$. Inserting arbitrarily many turns around the $T$ cycle produces genuine consecutive-$J$ intervals of unbounded translation length. Eventual periodicity therefore yields a computable progression

$$
k=k_0+jd\in A\quad(j\in\mathbb Z_{\ge0}),\qquad k_0\ge0,\quad d\ge1.
$$

Set $\beta=dq/L$. It lies in $K$ and is irrational, since rational $q/L$ would imply rational $p/q$. Thus it is quadratic irrational and has an effective bounded partial-quotient bound $A_0$ from its periodic continued fraction. For all sufficiently large integers $N$, take the largest convergent denominator $q_i\le N$. Then $q_i>N/(A_0+1)$. Over any block of $q_i$ consecutive indices, the rotation points for $\beta$ are within $1/q_i$ on the normalized circle of a translated regular $q_i$-grid: the convergent numerator permutes the grid and the convergent error is less than $1/(q_iq_{i+1})$. Their maximum circular gap is at most $3/q_i$. A block of $N$ points has no larger gap. The same applies to $-\beta$ and any starting index. Rescaling gives an effective $G>0$ such that the phases $(-kq)\bmod L$ over any $N$ successive indices $j$ have maximum circular gap at most $G/N$; for example enlarge $3L(A_0+1)$ to handle initial cases.

Use the block $j=N,\ldots,2N-1$. For $h>0$, choose the phase immediately below $W\bmod L$ and lift it by an integer multiple of $L$ to $D\in[W-G/N,W]$. For $h<0$, choose the phase immediately above $-W\bmod L$ and lift it to $D\in[-W,-W+G/N]$. For large $N$ with $G/N<W$, these are one-sided approximations inside the strip, with

$$
0\le W-sD\le G/N,\qquad \ell(D)=|h|(W-sD)\le |h|G/N.
$$

The lift gives an integer $a=(D+kq)/L=kq/L+O(1)$. Because $0<q/L<1$ and $k\ge k_0+Nd$, for every sufficiently large $N$ this $a$ satisfies $0\le a\le k$; hence $b=k-a\ge0$ and the pair is admissible. Nonresonance excludes equality to the endpoint for these actual counts. No assumption on endpoint counts outside $A$ is used.

Fix $H\ge\max(1,2|h|G)$ and choose $N=\lfloor H/\epsilon\rfloor+1$. Decrease $\epsilon_0\le1$ so that all preceding initial conditions hold for every $0<\epsilon\le\epsilon_0$. Then $\ell(D)\le\epsilon/2$ and

$$
t\le k_0+2dN+1\le\frac{C_2}{\epsilon},\qquad
C_2=k_0+1+2d(H+1).
$$

The physical cycle construction of Theorem 224.1 attains this count rate, so

$$
V-\lambda\ge\frac{\epsilon^2}{2C_2}>0.
$$

For completeness, attainment of the count supremum follows from the same finite cutoff as §225: a witnessed positive excess rate $r$ eliminates every $t>\epsilon/r$, since $\ell\ge0$. Retain equality at the cutoff and maximize over the finitely many remaining pairs. For every maximizing pair, its excess $r_*=V-\lambda$ consequently satisfies

$$
t>\frac{c_0}{\epsilon},\qquad
\frac{\epsilon^2}{2C_2}\le r_*=\frac{\epsilon-\ell(D)}t\le\frac\epsilon t,
\qquad t\le\frac{2C_2}{\epsilon}.
$$

Thus take $c_V=1/(2C_2)$, $C_V=1/(4c_0)$, $c_t=c_0$, and $C_t=2C_2$. This includes all tied maximizers and hence the first optimal length. A simple directed cycle in the relevant $G_k$ has at most $|S|\le n$ vertices. The §224 construction alternates the forward and reversed LETTER orders, traversing the cycle twice if needed to close the phase, without requiring reverse controller edges. It therefore gives a period of duration at most $2nt$ for each maximizing pair. The bounded start comparisons and unfinished-prefix estimates of §224 transfer the attained limiting rate to the actual whole-word Bob response for each allowed initial-vertex convention. $\square$

Provenance and scope. Meyerovitch and Young's arXiv:2603.21449v1 Question 6.1 supplies the offline model, with authorship and CC BY 4.0 attribution as in §227. This consequence is `repo-derived`. Earlier §221 already supplies the algebraic-norm upper-bound mechanism and the one-sided continued-fraction lower-bound mechanism, including matching quadratic onset for the primitive directed congruence-cycle family. Accepted #1289 §§224–225 supplies exact count rates, their physical realization, Boolean length languages, and the finite positive-witness cutoff. The addition here combines those ingredients for every cyclic interchangeable-label controller satisfying the separate length-cycle condition and admissible nonresonance, and proves the duration scale for every maximizing count block. No inherited mechanism is claimed as new.

The supplied `quadratic.txt` was independently audited against `proof.txt`, §§218–223, and accepted #1289 §§224–227; `quadratic-audit.txt` reached PASS with no mathematical correction required. Its audited proof SHA-256 is `4d3deca48552c41022bcdd77cc4b9e3771a27022ca075807294bd94c6e1474e7`. These persistent research originals supply the author argument and independent review; this appendix incorporates the full argument rather than adding a duplicate fixture. Publication uses the repository writing and scoped-ingest skills; the publication editor checks the statement, proof, and native atom correspondence after that completed independent audit. No additional review seat or Lean/kernel acceptance is asserted.

The duration assertion concerns maximizing count blocks in the exact theorem, not every block of every ultimately optimal word. The period bound is an existence bound for a chosen period; repeating it gives arbitrarily long period descriptions. The first optimal length assertion does not bound total count evaluations or the search needed by an arbitrary stopping rule. No limiting normalized quadratic coefficient, leading constant, arbitrary-controller lower bound, or unrestricted Q6.1 solution is claimed. Requests #1930 remains the sole formalization supplement target.

## 追加锚（本行以下为增补区）

## 229. Fixed incoming rows, physical translations and exact count envelopes

This batch follows §228 without changing earlier bytes or claims. Sections 229–230 strengthen the incoming-row quantifier of §§219–220 and give a closed-threshold restriction on physical translation-run lengths without the separate length-cycle hypothesis of §224. Sections 231–232 give explicit exact slices and a dense nonperiodic maximizing fixture outside that hypothesis. Section 233 controls the full literal pressure at critical width, including a matching reciprocal-temperature correction on the same fixture. Section 234 records antecedents, authorship, completed audits and remaining scope.

**convention 229.1 (Native offline game and centered rows).** Alice is a finite primitive directed multigraph with $n_A$ vertices, at least one reflection edge, and two interchangeable translation labels on each directed translation position. Its terminal vertex is free. Bob has the complete two-state directed graph, including both loops, and minimizes over an entire legal response after Alice's whole physical word is fixed; Bob's terminal vertex is free. Each original edge has duration one. Initial Alice and Bob vertices may independently be prescribed or free. Fix $p,q,R>0$, $L=p+q$, $W=2R$, $I=[-R,R]$, and $C=\operatorname{clip}_I$. The literal matrices, in the convention of (219.1), are

$$
Q(d,t)=\begin{pmatrix}t+d/2&t+d/2+R\\t-d/2+R&t-d/2\end{pmatrix},\qquad
P=Q(p,t_P),\quad N=Q(-q,t_N),\quad
J=\begin{pmatrix}\rho+R&\rho\\\rho&\rho+R\end{pmatrix}.
$$

For a finite row $(m+x/2,m-x/2)$ with $x\in I$, translation by $d$ sends $x$ to $C(x+d)$ and adds $t_d-|x+d-C(x+d)|/2$ to $m$. Reflection sends $x$ to $-x$ and adds $\rho$, with positive reward sign as written. The terminal score is $m-|x|/2$. A free Bob start has row $(0,0)$. A prescribed Bob start is singular before its first edge, but that original first edge produces a finite row in $I$. More directly, replacing only the first Bob edge with the same first destination proves for every nonempty physical word $w$

$$
0\le F_{\mathrm{fixed}}(w)-F_{\mathrm{free}}(w)
\le D_0:=R+\max(p,q).
$$

This is the uniform comparison of (219.4), also valid separately on any restricted Alice language. Finite-row lemmas below are first used from a free Bob start, then transferred by this bound; they are not applied to a singular row. Min-plus multiplication and common scalar shifts preserve componentwise row order. Computing prefix-minimum rows determines a whole Alice word and never asks Bob to reveal an actual edge.

**theorem 229.2 (Attainable count envelope at every fixed incoming row).** Assume $W\ge L$. Fix any legal length-$k$ translation skeleton, any counts $a,b\ge0$ with $a+b=k$, and any finite incoming row with phase $x\in I$. Put $D=ap-bq$ and $T=at_P+bt_N$. Some physical ordering of these counts on that skeleton attains exactly the row obtained by the virtual matrix $Q(D,T)$: its final phase and mean gain are

$$
y_*=C(x+D),\qquad g_*=T-\frac{\operatorname{dist}(x+D,I)}2.
$$

That row dominates both columns of every other ordering with those counts. The ordering may depend on the incoming row. Composing these envelopes on successive prescribed skeletons and counts, with the intervening actual $J$ edges, gives an attainable optimal ending row for those data; one original Alice word attains both columns together.

*Proof.* The closed intervals $[-R,R-p]$ and $[q-R,R]$ cover $I$. While both counts remain, choose an available letter that does not clip. Once one count vanishes, the tail is monotone. No earlier clip has occurred, so the unprojected final displacement is still $x+D$; the monotone tail ends at $C(x+D)$ with total absolute overshoot $\operatorname{dist}(x+D,I)$. This includes endpoint contacts and empty counts. Interchangeability makes every chosen label legal on the given skeleton.

For another ordering ending at $y\in I$, let $S$ be its total absolute overshoot. Telescoping signed overshoots gives $S\ge|x+D-y|$, and the one-dimensional projection identity gives

$$
|x+D-y|=\operatorname{dist}(x+D,I)+|y_*-y|.
$$

Its mean is consequently smaller by at least $|y_*-y|/2$, precisely the criterion for componentwise dominance of the two rows. Row monotonicity and scalar homogeneity propagate this inequality through every later genuine matrix and envelope. Induction realizes the composed envelope physically. The virtual matrix represents the envelope on incoming phases in $I$; it does not assert that one ordering realizes it simultaneously for all incoming rows. $\square$

## 230. A closed-threshold cutoff on native translation-run lengths

**theorem 230.1 (Conditional run truncation, including equality).** In Convention 229.1 assume $W\ge L$ and put

$$
h=\frac{t_P-t_N}{L},\qquad
\lambda=\frac{qt_P+pt_N}{L},\qquad |h|\le\frac12.
$$

For every real $z>\lambda$, define

$$
B=(|h|+1/2)W,\qquad
F=\left\lfloor\frac B{z-\lambda}\right\rfloor,\qquad
K=n_A-1+F,\qquad
\delta=(z-\lambda)-\frac B{F+1}>0.
$$

Restrict the physical Alice language by requiring every maximal translation run, including its first and last runs, to have length at most $K$. Let $V$ be the original limiting optimized score per physical step. Let $V_K$ be the limsup of the restricted optimized score rates, with the same permitted starts and value $-\infty$ at lengths without an admissible word. Then

$$
V_K\le V,\qquad V\ge z\ \Longrightarrow\ V_K=V.
$$

Every comparison $<,\le,=,\ge,>$ against $z$, or against any $u\ge z$, is therefore preserved, including $V=z$. This is a finite controller/alphabet reduction with phase still in $I$: record the run counter, or use macros of lengths $0,\ldots,K$, retaining actual endpoints, count envelopes from Theorem 229.2, and the native durations and intervening physical $J$ edges. No length-cycle hypothesis on Alice is required.

*Proof.* Write $t_P=\lambda+hp$ and $t_N=\lambda-hq$. For a translation run of length $k$ from phase $x$ to $y$, let $D$ be its total displacement before clipping and $S$ its total absolute overshoot. Signed overshoots give $|D-(y-x)|\le S$, so its mean gain obeys

$$
g=k\lambda+hD-S/2\le k\lambda+h(y-x).
$$

Delete directed cycles from its translation skeleton to obtain a path between the same Alice endpoints of length $k_0\le n_A-1$, allowing $k_0=0$ when those endpoints coincide. From any $x\in I$, the interval cover permits an uncut label at every step of this shorter path. If its final phase is $y_0$, its gain equals $k_0\lambda+h(y_0-x)$ and $|y_0-y|\le W$.

For a real $u\ge z$, subtract $u$ from every physical matrix entry, thereby subtracting $u$ per native step and leaving phases unchanged. The shorter row exceeds the longer row in each component by at least

$$
(u-\lambda)(k-k_0)-(|h|+1/2)|y_0-y|
\ge(u-\lambda)(k-k_0)-B.
$$

If $k>K$, then $d=k-k_0\ge F+1$, whence this is at least

$$
(z-\lambda)d-B\ge\delta d.
$$

The strict positive bonus remains valid when $B/(z-\lambda)$ is an integer. Keep the next actual $J$ edge, with its original endpoints and reward, and proceed run by run. Previously accumulated scalar bonuses propagate through later row operations. This constructs, from every free-Bob-start original word $w$ of length $n$, a legal restricted word $w'$ of length $n'\le n$, with the same initial and final Alice vertices and

$$
W_u(w')\ge W_u(w)+\delta(n-n'),\qquad
W_u(w)=F(w)-u|w|.
$$

The induction also covers words with no $J$, successive $J$ edges, zero-length shortcuts, and the first and last runs. Bob is never restarted between pieces.

Inclusion gives $V_K\le V$. If $V\ge z$, apply the comparison with $u=V$. If $V_K<V$, the definition of limsup gives $\epsilon>0$ and finite $C_0$ such that every restricted word, including the empty word, satisfies $W_V(w')\le C_0-\epsilon n'$. The finitely many remaining short horizons are absorbed in $C_0$. Consequently every original word satisfies

$$
W_V(w)\le C_0-\epsilon n'-\delta(n-n')
\le C_0-\min(\epsilon,\delta)n,
$$

contrary to optimized original rates tending to $V$. Thus $V_K=V$. When $V<z$, inclusion puts $V_K<z$, which proves all the stated threshold comparisons as well. The original primitive connector argument of §221 supplies existence and Alice-start independence of $V$. Shortening itself preserves each prescribed Alice start and assumes no primitivity or limit for the restricted language. A cycle containing $J$ survives after shortening each translation stretch, so arbitrarily long restricted words exist. Finally the uniform same-column first-edge comparison in Convention 229.1 transfers both optimized limsups and the conclusion to each prescribed Bob start. $\square$

## 231. Alphabet dominance and a paired-reflection sign certificate

**proposition 231.1 (Closed large-tilt exact slices and zero tilt).** Use Convention 229.1 with represented data in $K=\mathbb Q(\sqrt2)$. If $t_P-t_N\ge L/2$, removing $N$ preserves every optimized finite-horizon score. If $t_N-t_P\ge L/2$, removing $P$ does so. These assertions include equality and do not require $W\ge L$. With surviving translation step $d\ne0$, exact reachable-state exploration and a largest reachable cycle mean compute the value in $K$, decide every closed field threshold, and produce a physical eventually periodic maximizing word. The phase graph has

$$
O\bigl(n_A(1+W/|d|)\bigr)\text{ vertices},\qquad
O\bigl(|E_A|(1+W/|d|)\bigr)\text{ edges}.
$$

Its cycle mean needs $O(\text{vertices}\cdot\text{edges})$ exact operations, with polynomial bit cost per operation in input length and the logarithms of these geometric bounds. This is a pseudopolynomial geometric size bound. If instead $h=0$ and $W\ge L$, the value is the largest cycle mean of the original controller skeleton with translation weight $\lambda$ and reflection weight $\rho$; an eventually periodic physical maximizing word need not exist.

*Proof.* With $\Delta=t_P-t_N$, the literal difference is

$$
P-N=\begin{pmatrix}\Delta+L/2&\Delta+L/2\\\Delta-L/2&\Delta-L/2\end{pmatrix}.
$$

The asserted entrywise dominance works even before the first finite row. Replacing dominated labels keeps the controller path and duration. With one translation and $J$, all reachable phases lie in

$$
\bigl(d\mathbb Z\cup(R+d\mathbb Z)\cup(-R+d\mathbb Z)\bigr)\cap I.
$$

Free start is zero, a prescribed first step is an endpoint, strict clipping returns an endpoint, translation preserves each coset until clipping, and reflection permutes these cosets. Each contributes at most $\lfloor W/|d|\rfloor+1$ points. Retain actual Alice vertices, physical edges and duration-one gains. The largest reachable cycle mean is the value, and a reachable maximizing cycle gives an eventual physical period. All phases and gains lie in $K$. Represent a phase by $sR+kd$, $s\in\{0,1,-1\}$, with $O(\log(2+W/|d|))$ bits for $k$. Clear input denominators once; finite path sums and division by cycle lengths have polynomial coefficient bit size. Exact signs in $K$ use rational signs and squaring. This gives the stated operation and bit bounds, applying the finite physical-graph method already established in Continuation I §§63–65 and §97.

At $h=0$, every translation has reward $\lambda$ and clipping only loses reward. Every controller skeleton can realize its full mean weight by choosing an uncut label at each translation; reflection adds $\rho$ exactly. If $M_n$ is the largest skeleton weight, free Bob start gives $M_n-R/2\le\max F(w)\le M_n$. Thus the value is its ordinary maximum cycle mean. For one vertex, irrational $p/q$ and $\rho<\lambda$, any period containing $J$ loses positive reward density, and a pure-translation period has nonzero displacement and positive clipping-loss density. This proves the qualification. Fixed starts follow from Convention 229.1 and primitive connectors. $\square$

**theorem 231.2 (Paired-reflection sign class).** In Convention 229.1 assume $W\ge L$, $|h|\le1/2$, and signs $s(v)\in\{+1,-1\}$ on Alice vertices such that each $J$ edge joins opposite signs and both endpoints of every translation edge have sign $+1$. Then $V$ is exactly the ordinary controller maximum cycle mean with translation weight $\lambda$ and reflection weight $\rho$. Sign feasibility is decidable by parity constraints with all translation endpoints pinned $+1$. No condition on separate block-length graphs is needed. For represented field data this gives terminating exact output in $K$ and all closed comparisons, although a physical maximizing label sequence need not eventually repeat.

*Proof.* In the oriented phase $y=s(v)x$, a physical $J$ fixes $y$ and adds $\rho$. Every translation has $s=+1$ at both ends. The estimate in Theorem 230.1 gives gain at most $\lambda+h(y'-y)$, with equality for an uncut step. The interval cover realizes equality on every prescribed skeleton edge, and the potential telescopes through all translations and all reflections. Starting from free Bob row zero, the resulting terminal term is $hy_n-|y_n|/2\le0$; for the uncut construction it is at least $-(|h|+1/2)R$. Hence, with the same $M_n$ as above,

$$
M_n-(|h|+1/2)R\le\max_{|w|=n}F(w)\le M_n.
$$

A maximizing skeleton cycle with a fixed connector gives all-horizon rates up to a bounded correction. Physical labels are chosen from literal computed phases. The same start comparisons finish the proof. This is an elementary explicit certificate in the oriented-potential framework of Continuation III §§180–182, not a new general potential method. $\square$

## 232. A positive-gap optimizer with dense phases and no eventual physical period

**proposition 232.1 (A centered fixture outside the length-cycle hypothesis).** Set

$$
p=\sqrt2,\quad q=1,\quad R=5/4,\quad
t_P=p/4,\quad t_N=-1/4,\quad\rho=3.
$$

Alice has a translation loop at $A$, a translation edge $A\to B$ (both labels on each), and exactly the reflection edges $B\to C$, $C\to A$. This controller is primitive and satisfies Theorem 231.2 with signs $(+,+,-)$. Its exact native value is $V=2>\lambda=0$, with $h=1/4$. It has a physical maximizing word whose phases at $A$ are dense in the centered half-open band of width $L$, but every eventually periodic physical Alice word is suboptimal. The separate post-$J$ graphs of §224 are all acyclic. Theorem 230.1 at the closed threshold $z=2$ gives $B=15/8$, $K=2$, $\delta=1/8$; the dense optimizer already has every translation run of length one. The value, density and nonattainment assertions also hold when only the radius is changed to $R=L/2$.

*Proof.* Strong connectivity and the loop give primitivity. On post-$J$ vertices $\{A,C\}$, $G_0$ has just $C\to A$, and each $G_k$, $k\ge1$, has just $A\to C$. Neither has a cycle. A complete $A$-circuit has $k\ge1$ translations of skeleton weight zero followed by two reflections of total weight $6$, with duration $k+2$. The skeleton loop has weight zero, so Theorem 231.2 gives $V=2$.

For an explicit optimizer use $A\to B\to C\to A$ always. At $A$, with $x\in[-L/2,L/2)$, choose $P$ when $x<L/2-p$ and $N$ otherwise. This is addition of $p$ modulo $L$ in that band, hence gives a dense nonperiodic orbit from zero. Both reflections restore its phase. After $j$ circuits,

$$
m_{3j}=6j+x_j/4,\qquad
F(w_{[1,3j]})=6j+x_j/4-|x_j|/2.
$$

The correction is bounded at every intervening native horizon, yielding rate $2$. The band lies in $I$ at either stated radius. Primitive connectors and the uniform row bounds transfer this rate to the prescribed starts.

For a tail period containing $J$, rotate the period to start at $A$. It has $c\ge1$ complete circuits and $k\ge c$ translations. If $k>c$, its upper rate is $6c/(k+2c)<2$. If $k=c$, write $D=ap-bq$ for its total pre-clipping displacement. Irrationality implies $D\ne0$. Over $j$ periods the oriented phase change is bounded by $W$, so total absolute overshoot is at least $j|D|-W$. The exact gain identity bounds the total mean gain by

$$
6jc+h(y_{\mathrm{final}}-y_{\mathrm{initial}})
-(1/2-|h|)(j|D|-W).
$$

Dividing by duration $3jc$ gives rate at most $2-|D|/(12c)<2$. A period without $J$ stays on the translation loop and has upper rate zero. Finite prefixes do not affect these bounds, by row nonexpansiveness and bounded terminal corrections. Finally $W=5/2$ gives $B=15/8$, $\lfloor B/2\rfloor=0$, $n_A=3$, $K=2$, and $\delta=1/8$. Thus the run cutoff cannot in general be followed by a periodic-attainment assumption, even strictly above the translation baseline. $\square$

## 233. Full physical pressure and a matching zero-temperature correction

**theorem 233.1 (Critical-width paired pressure).** Use Convention 229.1 and the sign class of Theorem 231.2, now with $W=L$, $|h|<1/2$ and irrational $p/q$. On every translation ordered pair assume one physical edge per label. More generally allow equal nonzero multiplicities of $P,N$: fix a bijection and retain its index as a distinct parallel translation position. Reflection parallel edges retain their physical identities with arbitrary multiplicities. The collapsed controller used below keeps each such position once, not twice. Give it reward $r(e)=\lambda$ on translation positions and $r(e)=\rho$ on reflection edges, and weighted adjacency $A_\beta(u,v)=\sum_{e:u\to v}\exp(\beta r(e))$.

For $\beta\ge0$, let $Z_n(\beta)$ sum $\exp(\beta F(w))$ over all original physical Alice walks of length $n$, where $F(w)$ is the minimum whole-word Bob payoff with both Bob endpoints free. Alice's initial vertex may be fixed or free, and both terminal vertices remain free. Then

$$
\mathcal P(\beta)=\lim_{n\to\infty}\frac{\log Z_n(\beta)}n
$$

exists and is the same for either independently prescribed start. Put $\mathcal P_{\mathrm{sk}}(\beta)=\log\operatorname{spr}(A_\beta)$ and let $V$ be the maximum weighted controller cycle mean. For every irrational $p/q$,

$$
\mathcal P(\beta)-\mathcal P_{\mathrm{sk}}(\beta)\longrightarrow0
\quad(\beta\to\infty).
$$

Choose any vertex potential $\psi$ with $r(e)-V+\psi(u)-\psi(v)\le0$ on every edge $u\to v$. Let $H$ be the graph of zero-slack edges and let $A_H$ count its parallel edges as just specified. Then

$$
\mathcal P(\beta)=\beta V+\log\operatorname{spr}(A_H)+o(1).
$$

If $p,q\in\mathbb Q(\sqrt2)$, both displayed errors are $O(1/\beta)$. For the physical fixture of Proposition 232.1 at radius $R=L/2$, $V=2$, $\operatorname{spr}(A_H)=1$, and the correction has matching order:

$$
\mathcal P(\beta)-2\beta=\Theta(1/\beta).
$$

The fixture retains a positive gap above $\lambda$ and has no eventually periodic physical maximizing word. Every clock in the partition sum and in this conclusion is the original duration-one clock; a circuit of that fixture lasts three steps.

*Proof.* First establish pressure existence for the literal score. At fixed Alice start $v$, primitivity supplies connectors of a common length $M$ from every terminal vertex back to $v$. Concatenate any $k$ length-$n$ words starting at $v$, each followed by its prescribed connector. Fixed segment boundaries make this injective in the $k$ chosen words. The free-endpoint Bob minimum over a concatenation is at least the sum of segment minima. All entries are finite, so a constant $C$ bounds connector scores below by $-CM$. Append one fixed legal suffix of any required remaining length less than $n+M$, losing at most $C(n+M)$. At every long horizon this gives lower limiting pressure at least

$$
\frac{\log Z_n^v(\beta)-\beta CM}{n+M}.
$$

Let $n$ approach the upper limiting pressure to prove the limit. Common-length connectors between starts give equal pressures; summing finitely many starts gives the same free-start pressure. Convention 229.1 changes every word score by a bounded amount for prescribed Bob start, hence leaves this limit unchanged. This is the finite-connector pressure mechanism of Continuation IV §194. We may now use a fixed Alice start and free Bob row.

Next quantify clipping. In oriented coordinate $y=s(v)x$, each $J$ fixes $y$. For a translation write $z=y+d-C(y+d)$ for signed overshoot. Its exact mean gain is

$$
\lambda+h(y'-y)-(|z|/2-hz).
$$

Set $Q=\sum(|z|/2-hz)$, $a=1/2-|h|>0$, $b=1/2+|h|$ and $S=\sum|z|$. Starting from the free row, the exact whole-word identity is $F(w)=r(w_{\mathrm{sk}})+hy_{\mathrm{final}}-Q-|y_{\mathrm{final}}|/2$. The endpoint potential and free-terminal correction yield, for every physical word over controller path $w_{\mathrm{sk}}$,

$$
r(w_{\mathrm{sk}})-C_0-bS\le F(w)
\le r(w_{\mathrm{sk}})+C_0-aS,\qquad
C_0=|h|W+R/2.
$$

At $W=L$, the threshold is $y_*=R-p=q-R$. Declare the canonical label to be $P$ for $y<y_*$ and $N$ for $y\ge y_*$. This is an uncut rotation by $p$ on the circle of length $L$. Call use of the other label exceptional, including $P$ at the tie. Its overshoot magnitude is $|y-y_*|$ and its output is an endpoint, including the zero-cost tie. Thus every exceptional translation returns to the same endpoint class on that circle. If consecutive exceptions have a gap of $\ell$ translation steps, the second one's cost is at least

$$
d_\ell=\operatorname{dist}(\ell p,L\mathbb Z).
$$

There are $\ell-1$ ordinary rotations in between; subtracting $y_*=R-p$ from the next input gives $\ell p$ modulo $L$. Reflection steps do not change oriented phase. For a fixed controller path the subset of exceptional translation positions determines the entire physical label word. Multiplicity indices remain part of the controller path. A canonical uncut physical word exists on every such path.

Thus the actual partition sum is a sum over controller paths and all their exceptional subsets, with weight given by that exact whole-word identity. The translation entry with $k$ paired indices is $k e^{\beta\lambda}$, not $2k e^{\beta\lambda}$: the binary physical choices are precisely the inner subset sum. No row-envelope maximization replaces this sum, and Bob's whole-word minimum is taken before exponentiation.

Fix $\gamma>0$ for which

$$
\mathcal R_\beta(\gamma)=\sum_{\ell\ge1}
\exp(-\gamma\ell-\beta a d_\ell)<1.
$$

For one controller path with $m\le n$ translation steps, remove the factor $\exp(\beta r(w_{\mathrm{sk}})+\beta C_0)$. The word with no exception contributes at most one. For a word with exceptions, choose its first exceptional position in at most $m$ ways, drop that first charge, and let its later gaps be $\ell_1,\ldots,\ell_j$. Their sum is at most $m$, so its relative weight is at most $e^{\gamma m}\prod_i e^{-\gamma\ell_i-\beta a d_{\ell_i}}$. Summing all positive gaps, even those that do not fit, gives the upper bound

$$
1+\frac{m e^{\gamma m}}{1-\mathcal R_\beta(\gamma)}.
$$

The canonical word gives the lower factor $e^{-\beta C_0}$ per controller path, with no exponential loss in $n$. Finite irreducible Perron–Frobenius theory therefore gives

$$
0\le\mathcal P(\beta)-\mathcal P_{\mathrm{sk}}(\beta)\le\gamma.
$$

For every fixed $\gamma>0$, all $d_\ell>0$ by irrationality; domination by $\sum e^{-\gamma\ell}$ implies $\mathcal R_\beta(\gamma)\to0$. This proves convergence without a rate assumption.

For field data $\alpha=p/L$ is quadratic irrational. There is $\kappa>0$ with $d_\ell\ge\kappa/\ell$ for all $\ell\ge1$. Indeed write $\alpha=(u+v\sqrt2)/D$ with integers $u,v,D$, $D>0$, $v\ne0$. For a nearest integer $j$ to $\ell\alpha$, the nonzero algebraic numerator $\ell u+\ell v\sqrt2-Dj$ has nonzero integer norm, and its conjugate has magnitude at most $C\ell$. Thus $|\ell\alpha-j|\ge1/(DC\ell)$; multiply by $L$. Decrease $\kappa$ to be less than $L/2$. The same inequality gives circular separation at least $\kappa/m$ for rotation points in any block of $m$ consecutive indices.

Choose small $\epsilon>0$, let $m=\lfloor\epsilon\beta\rfloor$ and $s=\kappa/m$. In each block the points are $s$-separated on the circle. On either half-circle their distances to zero are $s$-separated linearly. In the first block all distances are at least $s$, giving

$$
\sum_{\ell=1}^m e^{-\beta a d_\ell}
\le\frac{2e^{-\beta a s}}{1-e^{-\beta a s}}.
$$

In every later block the bound is $2/(1-e^{-\beta a s})$. Choose $\epsilon$ so the first bound is less than $1/4$, using $\beta s\ge\kappa/\epsilon$. For $\gamma=A/\beta$, the later blocks, indexed by $j\ge1$, have the additional factor $e^{-\gamma jm}$; for large $\beta$, $m/\beta\ge\epsilon/2$. Their sum is at most

$$
\frac{2}{1-e^{-a\kappa/\epsilon}}
\frac{e^{-A\epsilon/2}}{1-e^{-A\epsilon/2}}.
$$

Take $A$ large so this is less than $1/4$. Then $\mathcal R_\beta(A/\beta)<1$, proving the $O(1/\beta)$ upper bound.

To identify the constant term, take $\psi(v)$ as the greatest path weight from a new zero-weight source to $v$ for edge weights $r(e)-V$. There are no positive cycles, so vertex-simple paths suffice and $\psi$ is finite. Diagonal similarity after factoring out $e^{\beta V}$ gives entries which are sums of exponentiated nonpositive slacks. They converge to $A_H$; a maximizing cycle lies in $H$, so $\operatorname{spr}(A_H)\ge1$. The error in entries decays exponentially. This also gives exponential spectral-radius error even when $A_H$ is reducible: on a bounded eigenvalue disc its characteristic-polynomial coefficients change by $O(\eta)$ when entries change by $O(\eta)$; factoring the limiting polynomial shows each perturbed eigenvalue lies within $O(\eta^{1/n_A})$ of a limiting eigenvalue. Entrywise monotonicity supplies the opposite radius bound. Hence

$$
\mathcal P_{\mathrm{sk}}(\beta)
=\beta V+\log\operatorname{spr}(A_H)+O(e^{-c\beta})
$$

for some $c>0$, or with zero error if there are no negative slacks. All cycles in $H$ are maximizing and all maximizing cycles have zero slack, so different admissible potentials give the same spectral radius. Combining this with the renewal bound proves the expansions.

Finally use the radius-$L/2$ fixture of Proposition 232.1. The skeleton loop has weight zero and the three-cycle has rewards $0,3,3$. Thus $V=2$ and the only cyclic component of $H$ is that single three-cycle, giving $\operatorname{spr}(A_H)=1$. Restrict to physical paths that repeat this three-cycle. A fixed prefix of one circuit with an exceptional translation takes the free starting row to an endpoint at $A$, with a bounded fixed score for each $\beta$.

Let $q_j$ be convergent denominators of $\alpha=p/L$. Then

$$
d_{q_j}<L/q_{j+1}\le L/q_j,\qquad
q_{j+1}<(L/\kappa)q_j.
$$

For any fixed large constant $C$ and every sufficiently large $\beta$, choose two successive denominators $q_j,q_{j+1}$ both at least $C\beta$ and both at most $C'\beta$, for a fixed $C'$. From either physical endpoint, a block of $\ell=q_j$ or $q_{j+1}$ circuits takes canonical translations except for the last one, which is exceptional and returns to an endpoint. Its only charge has overshoot magnitude exactly $d_\ell$ for these large denominators: the circular return lies in a threshold neighborhood of radius less than $\min(p,q)$, which unwraps in the actual interval. Its charge is at most $bL/(C\beta)$.

A tile takes either successive block order $(q_j,q_{j+1})$ or $(q_{j+1},q_j)$, giving two distinct physical words of equal native duration $3(q_j+q_{j+1})$. The first exceptional position distinguishes the orders from either entry endpoint. The exceptional subset is recoverable from the literal phase, so $k$ independent tile choices give $2^k$ distinct physical words of the same duration, following the fixed prefix. Endpoint terms telescope once for the whole word and remain bounded in $k$; each tile pays at most $2bL/(C\beta)$. Choose $C$ so $2bL/C<\log(2)/2$. The pressure limit along these lengths then gives

$$
\mathcal P(\beta)-2\beta
\ge\frac{\log(2)/2}{3(q_j+q_{j+1})}\ge\frac c\beta>0.
$$

The upper bound applies to this same physical game, proving the matching order. This pressure argument is independent of the strictly super-baseline shortening theorem. $\square$

## 234. Antecedents, completed independent audits and limits of this batch

Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4 equation (6) and Question 6.1](https://arxiv.org/abs/2603.21449), supply the original whole-walk offline game and both universal questions: a terminating exact-output algorithm for all finite primitive graph pairs with payoffs in $\mathbb Q(\sqrt2)$, and membership of every such value in that field. Their authorship and CC BY 4.0 attribution are retained. The version used for these proofs is v1; no new live-version check or general Q6.1 solution is asserted. These additions are `repo-derived`, with no external priority claim.

The immediate arithmetic and geometric antecedents are Continuation V §§219–220: the literal row recurrence, start comparison, interval rotation, clipping telescope, and greedy count ordering with a suitably selected entering phase. Theorem 229.2 strengthens that quantifier to every fixed incoming row and proves a simultaneously attainable two-column envelope for that row. Continuation I §63 already gives a positive-witness cutoff between actual strict resets; §§63–65 and §97 give finite one-translation/reflection reachability and exact cycle means. Theorem 230.1 instead shortens translation runs between actual reflections, including runs without any strict clip, with a strict bonus per deleted physical step. It removes the separate length-cycle assumption for this conditional run restriction, not for the full count-block formulas of §§224–228. Proposition 231.1 applies the existing two-matrix theory after the elementary alphabet-dominance observation, adding the explicit three-coset geometric bound.

Continuation III §§180–182 already develops oriented supporting potentials and cap equality. Theorem 231.2 and the zero-tilt slice are elementary controller-weight certificates in that framework. The manuscript *Weighted synchronized quadratic strips*, §§18–20, already has exact field values, aperiodic optimizing paths and failure of eventual periodic attainment, including strict separation from its selected mean. Proposition 232.1 supplies an explicit witness in this centered paired-reflection class, beyond §224's hypothesis, with $V>\lambda$ and a bounded-run optimizer; it does not claim the general nonperiodicity phenomenon as new.

Continuation IV §194 already supplies pressure existence and start invariance. Continuation I §§67–78 has physical ground-entropy and renewal arguments on other fixtures; Continuation II §150 explicitly distinguishes zero-temperature value reductions from finite-temperature pressure and multiplicity equivalence. Finite-graph critical entropy is standard Perron/cycle-mean algebra. The new pressure step here compares the full literal paired-controller pressure to its correctly counted skeleton at critical width using actual endpoint-class returns, and proves a matching $\Theta(1/\beta)$ correction on the same dense nonperiodic fixture. The independent reviews compared the pinned Theory antecedents, including all 13 Meyerovitch–Young manuscripts for the row/run claims, and found no identical statements of these scoped advances. This is a bounded repository comparison, not an exhaustive literature search.

Provenance follows the repository writing and scoped-ingest skills. The supplied author sources are preserved unchanged as `replay/q61-row-pressure/proof.txt` and `pressure.txt`; their SHA-256 values are respectively `385d0de48e56b1d45d295db43d1f8077dd5ea845c2145d3e07fccfd4777b827e` and `af28b811c3fe52fea857f8184a72023493efad01c1453c89d5370a14946e402d`. The research and independent review carriers were separate Codex CLI seats in the `consensus-rnd:sshx` workflow, from the same model family; publication serially integrates their completed reviews. The row/run audit and the separate pressure audit each reached terminal APPROVE against Theory pin `c5a957637755ccb5119337671879ac03efc33e2c` before publication. Their full scope and evidence are preserved as `audit.txt` and `pressure-audit.txt` in that packet. Publication incorporates the valid attribution refinements and the explicit physical counting, tie and clock details; neither review required a blocking mathematical repair.

The coordinating research seat also used Pro for an advisory greedy-block review. That response approved the row envelope and suggested a local bounded-excess estimate. Part of it inconsistently wrote the reflection reward with a minus sign; the literal positive $+\rho$ sign in (219.1) is used throughout this batch. Pro is not credited with the global shortening proof, closed-equality argument or pressure theorem. The complete proofs come from the supplied author sources, independently reviewed as just described. The publication editor checks the integrated proofs, native atom correspondence and portable replays; no extra Oracle call or review seat is asserted.

Run `python3 -B replay/q61-row-pressure/replay.py` and `python3 -B replay/q61-row-pressure/pressure-replay.py` from the Theory checkout. These compact exact standard-library replays reuse the accepted rational-pair arithmetic and literal matrices in `replay/q61-width-cap-219/replay.py`. The first reproduces 1,905 envelope-word comparisons, 4,518 controller words (3,936 shortened), 181 distinct exact optimizer phases, and 9,684 high-tilt fixed/free-start checks. The second checks both endpoint lifts at return denominators $5,12,29,70,169,408$ and 16 distinct four-tile choices, with native single-tile duration 297. Their exact outputs are preserved alongside the programs. The row/run audit independently checked 266,280 componentwise shortcut comparisons and additional recurrence, envelope, tilt and sign cases. The pressure audit independently checked literal complete Bob walks, paired multiplicity coding, endpoint ties, returns and prefix-glued tiles; its counts and methods are in the retained audit. Finite checks corroborate the examples; the proofs establish density, universal quantifiers and asymptotics.

Theorem 230.1 leaves a continuum of possible phases. Its row-dependent envelopes are not a finite universal list of replacement words, and its finite macro language is not a finite phase graph. It does not provide general dense-phase exact evaluation even above $\lambda$; at or below $\lambda$ this cutoff supplies no conclusion. Without a translation cycle, $\lambda$ is only a reference baseline and need not be attainable. The exact subclasses of §231 and earlier Theory retain their stated separate scopes.

The pressure theorem requires paired signs, equal nonzero paired translation multiplicities, critical width $W=L$, irrational $p/q$ and strict $|h|<1/2$. No extension to unequal multiplicities, other widths, unpaired controllers or a universal quantitative rate for arbitrary irrationals is proved. The matching lower bound concerns the specified physical fixture, not every graph. No exact leading reciprocal-temperature coefficient, finite-temperature equality with skeleton pressure, general Q6.1 algorithm or universal field-membership theorem, or Q6.2 paired-shift conclusion follows. These are ordinary mathematical claims; no Lean build, kernel verification, frozen coverage or official acceptance is asserted. Requests [#1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930) remains the sole formalization supplement target, with exact source atoms and revision supplied by native ingestion and protected publication.

## 追加锚（本行以下为增补区）

## 235. Exact centered values at a single translation/reflection hub

Meyerovitch and Young, “Rationality and computability of the covering radius for sofic shifts,” arXiv:2603.21449v1, §4 equation (6) and Question 6.1, supply the original offline game (CC BY 4.0). The row calculus, mirror construction and witness cutoff in §§218–225 and §229.2 are inherited. The new implication is the single-hub theorem, including separate even-return accounting and the original shortest odd duration. The following complete derivation retains the author’s ASCII notation.

**theorem 235.1 (exact centered values at a single translation/reflection hub).** For the physical offline game and the single-hub controller defined below, the exact value uses the shortest odd reflection return with its genuine original duration $r$. If there is no such return, $V=\max(\mu,\rho)$. If it exists, $V=\max(\mu,\sup_{a+b\in A}(H(a,b)+r\rho)/(a+b+r))$. All four independently prescribed/free Alice and Bob start conventions have this same limit. The exact algorithm includes the cutoff boundary and closed onset.

Proof and full specification, in the author’s notation:

```text
Choose p,q,R>0, W=2R >= L=p+q, and p/q irrational. Rewards t_P,t_N,rho
are arbitrary real numbers. Let I=[-R,R] and C(x)=clip_I(x). There are
exactly the following three physical 2-by-2 matrices, with row = Bob
source and column = Bob destination:

 Q(d,t) = [[t+d/2,   t+d/2+R],
           [t-d/2+R, t-d/2  ]],
 P=Q(p,t_P),   N=Q(-q,t_N),
 J=[[rho+R,rho],[rho,rho+R]].                              (1)

Bob's graph has both states and all four transitions, including loops.
Every original Alice edge has duration ONE. Alice fixes her whole legal
edge word before Bob minimizes over his whole responding walk. Both
terminal vertices are free. Alice's initial vertex and Bob's initial
vertex may independently be prescribed or free.

Alice's graph is the union of subgraphs G_T and G_J with vertex sets
V_T,V_J such that V_T intersect V_J={o}. There are no other vertices or
edges. Every edge of G_J is labelled J. Every directed translation
position of G_T carries both labels P and N; their physical parallel
identities may be retained and their multiplicities need not matter for
maximization. Both subgraphs are strongly connected and have at least
one edge, and their union is primitive. In particular G_T has a positive
length closed walk based at o and G_J has a directed cycle. These are
finite, checkable hypotheses on a supplied decomposition. The common
vertex o is called the hub.

Let

 A={k>=0: there is a length-k G_T walk from o to o}; 0 belongs to A,
 lambda=(q*t_P+p*t_N)/L,   h=(t_P-t_N)/L,
 mu=max(lambda,t_P-p/2,t_N-q/2),
 C_*=|h|W if |h|<=1/2, and C_*=W/2 otherwise.              (2)

If G_J has an odd length closed walk based at o, let r be its shortest
such length. Otherwise write r=absent. All r reflection edges remain
present in every construction below.

For integers a,b>=0, k=a+b in A, and D=ap-bq, set

 H(a,b)=k*lambda+h*D-(|D|-W)_+/2,
 B_r(a,b)=H(a,b)+r*rho,   (u)_+=max(u,0).                (3)

THEOREM. Under these hypotheses the optimized original scores A_n
satisfy A_n/n -> V for all four prescribed/free-start conventions, with
the same value. If r is absent, then

 V=max(mu,rho).                                          (4)

If r exists, then

 V=max(mu, sup_{a,b>=0, a+b in A} B_r(a,b)/(a+b+r)).       (5)

In particular the supremum includes a=b=0 and hence includes rho.
For represented p,q,R,t_P,t_N,rho in K=Q(sqrt(2)), V belongs to K and a
terminating exact algorithm computes V and decides every comparison
V<z, V<=z, V=z, V>=z, V>z for represented z in K.

More explicitly, when r exists put

 M=r*(rho-mu)+C_*.                                       (6)

If M<=0, V=mu, including equality. If M>0, V>mu, a maximizing count
pair exists, and an eventually periodic actual Alice word attains V
from every allowed start. Find any strict excess witness

 eta=B_r(a,b)/(k+r)-mu>0;

then it suffices to test all pairs with k in A and

 k+r <= M/eta.                                          (7)

The boundary in (7) is INCLUDED. Neither (4) nor the M<=0 branch asserts
periodic attainment of the translation baseline.

For the requested intermediate tilt, 0<|h|<1/2, mu=lambda and the exact
closed onset criterion is

 V=lambda  iff  rho <= lambda-|h|W/r,
 V>lambda  iff  rho >  lambda-|h|W/r,                    (8)

when r exists. This displays the dependence on the original reflection
clock explicitly.

3. LITERAL ROW CALCULUS, BOTH STARTS AND BOTH ORIENTATIONS

For a finite incoming row U=(m+x/2,m-x/2) with x in I, direct column
minima in (1) give

 P,N: x'=C(x+d), m'-m=t_d-|x+d-C(x+d)|/2;
 J:   x'=-x,     m'-m=rho.                              (9)

The terminal payoff is m-|x|/2, not the center m. These equations also
hold at every guard equality; a strict clip alone pays an overshoot.
Free Bob start is (0,0), so (9) applies from time zero. A singular
prescribed start is NOT substituted into the finite-row formulas.

For each fixed nonempty Alice word, replacing just the first edge of a
free-start minimizing Bob walk by the edge from the prescribed Bob
vertex to the same first destination proves

 0 <= F_fixed(w)-F_free(w) <= D_0=R+max(p,q).              (10)

All replacements are legal since Bob's graph is complete. The row-entry
differences in (1) prove this bound. Thus it is uniform over all words,
including restricted languages and words with arbitrary clipping.

For two finite rows U,V, if ||U-V||_infinity<=c then
V-c*1 <= U <= V+c*1 componentwise. The actual min-plus maps preserve
these inequalities through any whole word. Their terminal minima
therefore differ by at most c, uniformly in its length. Consequently
computing a period from any fixed virtual row does not restart Bob:
the SAME infinite physical word has the same rate from the actual
zero row. A prescribed Alice start reaches its desired starting vertex
by a fixed legal connector; its resulting finite row is compared in
exactly this way. The bounded connector time is retained and does not
change the limiting rate. Equation (10) handles prescribed Bob starts.

For explicit orientation bookkeeping let sigma=(-1)^(number of J edges
already read), and y=sigma*x. A J edge changes sigma to -sigma and x to
-x, and hence fixes y. A translation changes y by sigma*d minus its
signed overshoot. A J-only return of even length fixes x, and one of
odd length sends x to -x; its center gain is exactly its length times
rho. Thus both orientation sheets are retained. We do not replace an
odd return by an orientation-preserving action, and never identify the
original r edges with one unit of time.

4. TWO TRANSLATION LEMMAS

For a translation word of length k with counts a,b, input phase x,
output phase y, and total absolute overshoot S, the center gain is
k*lambda+hD-S/2. Telescoping the signed overshoots gives

 S>=|D-(y-x)|>=(|D|-W)_+.

Hence its center gain is at most H(a,b). In particular, for every
incoming phase in I and every legal translation-only path, not
necessarily based at o,

 center gain <= k*mu+C_*.                               (11)

For |h|<=1/2, mu=lambda and
hD-(|D|-W)_+/2 <= |h|W.
For h>1/2 put c=h-1/2. Then mu=lambda+c*p, and

 k*(lambda-mu)+hD-(|D|-W)_+/2
 =-c*L*b + [D-(|D|-W)_+]/2 <= W/2.

For h<-1/2 reflect D and interchange p,q and a,b. This proves (11)
for all rewards, including h=+/-1/2 and all closed contacts.

We also need exact attainment of the allowance H(a,b) as a reflected
block rate on ANY prescribed length-k skeleton. The intervals
[-R,R-p] and [q-R,R] cover I because W>=p+q. While both letter types
remain, choose one that does not clip. Once one type is exhausted the
tail is monotone. From input x this construction ends at C(x+D) with
absolute overshoot exactly dist(x+D,I). Both labels are available at
each prescribed skeleton position. All choices use the computed score
row of the word being constructed, never Bob's realized state.

If |D|<=W, start virtually at x_0=-R for D>=0 or x_0=R for D<0.
The construction is uncut throughout, ending at x_0+D. If u is its
letter order, then after an odd reflection return the reverse LETTER
order reverse(u), on the SAME directed translation skeleton, traverses
the negatives of the preceding phases in reverse order. The next odd
reflection return closes the phase at x_0. No reverse graph edge is
needed: the skeleton is again the given o-to-o walk, and each position
admits either letter. Each half has center gain

 k*lambda+hD+r*rho = B_r(a,b).

The total duration of this physical period is 2(k+r).

If D>W, start virtually at -R and use the same ordering construction.
It ends at R and pays absolute overshoot D-W. An odd reflection return
brings it back to -R. This physical period has gain B_r(a,b) and duration
k+r. If D<-W start at R instead; the argument is identical with the
signs reversed. The cases D=+/-W remain in the uncut construction.
The case k=0 is simply an odd J-only closed walk, repeated twice if
needed. These arguments prove physical attainment of every rate in
(5), using (9)--(10) to transfer virtual rows to actual starts.

5. LOWER BASELINES AND THE UPPER BOUND FOR EVERY WHOLE WORD

A translation cycle can be followed forever with all P labels. After
a bounded prefix its phase is R and its gain per original edge is
t_P-p/2. All N labels give t_N-q/2. For lambda, follow the cycle with
the uncut rotation on the band [-L/2,L/2): at phase x choose P when
x<L/2-p and N otherwise. Its phase update is addition of p modulo L,
with no clipping in I. Its center gain over k steps is
k*lambda+h*(x_k-x_0), so the terminal correction is bounded at every
native horizon. These constructions give all three terms of mu.
Every J cycle gives rate rho. Connectors and (10) transfer these lower
bounds to every start convention. The physical block constructions
in Section 4 supply every remaining lower rate in (5).

For the upper bound consider ANY original Alice word and its actual
finite-row trajectory from zero. An edge-type change can occur only
at the hub. The prefix before the first hub visit and the suffix
after the last hub visit are each entirely of one edge type. Their
translation gains satisfy (11), and their reflection gains equal
their lengths times rho. If there is no hub visit the entire word is
of one type and the same bounds suffice.

The middle hub-to-hub path decomposes at visits to o into excursions
entirely in G_T or entirely in G_J. Remove, just for accounting, all
even-length J excursions. Each such excursion acts as the identity
on x, adds its exact original length times rho to m, and retains that
many units in the total duration. Removing it permits concatenation
of adjacent T excursions without changing their phases or gains.

If there is no odd J return, all remaining T pieces concatenate into
one legal T word based at o. Equation (11) bounds its gain by its
length times mu plus C_*. Every removed J edge contributes rho. The
two boundary pieces contribute at most another 2C_* beyond their
lengths times max(mu,rho). The terminal correction is nonpositive.
Thus the whole payoff is at most n*max(mu,rho)+3C_*, proving (4).

Suppose an odd return exists, and let V_* be the right side of (5).
Then V_*>=mu and V_*>=rho, the latter using k=0. After accounting for
even J excursions as above, group the remaining translations before
each odd J excursion into one T closed walk of length k in A. If its
counts are a,b and the following odd J excursion has length ell, its
center gain is at most

 H(a,b)+ell*rho
 =B_r(a,b)+(ell-r)*rho
 <=(k+r)*V_*+(ell-r)*V_*=(k+ell)*V_*.                    (12)

Here ell>=r by the definition of the shortest odd return. This is the
only replacement inequality needed for longer odd returns; it retains
their ORIGINAL lengths. Any remaining trailing T word satisfies
(11). All even J contributions are at most their lengths times V_*.
The initial and final pure-type pieces are bounded as before. Therefore

 F(w)<=n*V_*+3C_*                                      (13)

for every original word from a free Bob start, irrespective of its
clips, phases, orientation sheet, beginning or ending position. The
constant is uniform in Alice's initial vertex. Prescribed Bob starts
add at most D_0 by (10).

Together with the lower constructions this proves the claimed value
formula. More explicitly, in the strict branch Section 6 supplies a
maximizing actual period, giving a lower bound nV-O(1) at EVERY large
horizon, including unfinished periods. In the other branches one of
the baseline constructions does the same. Thus the optimized limits,
not merely selected subsequential rates, exist and equal V.

6. EXACT TERMINATION, THE CUTOFF BOUNDARY, AND CLOSED ONSET

First decide whether an odd J return exists by reachability in the
finite parity graph (v,epsilon), where every J edge changes epsilon.
A shortest path from (o,0) to (o,1) gives r; if it exists,
r<=2|V_J|-1. Its physical edge identities are preserved. Membership
k in A is decidable by the k-th Boolean power of the T adjacency
matrix, or by length-indexed reachability. No finite-state hypothesis
on the phases is involved.

For r present, (11) gives the uniform count excess bound

 E(a,b):=B_r(a,b)-(k+r)*mu <= r*(rho-mu)+C_*=M.           (14)

If M<=0, every count-block rate is at most mu. Moreover rho<=mu, so
(5) gives V=mu even at M=0.

If M>0 a strict excess witness ALWAYS exists, as follows. Choose a
positive T closed-walk length d at o; all k=j*d belong to A. When
0<|h|<=1/2, mu=lambda, and the rotation residues
(-j*d*q) modulo L are dense, because q/L is irrational. For arbitrarily
large j one can choose an integer a such that D=aL-kq approaches
sign(h)*W from INSIDE [-W,W]. Since a=k*q/L+O(1) and 0<q/L<1, these
choices satisfy 0<=a<=k for large j; let b=k-a. Their translation
excess hD approaches C_*, and E(a,b) approaches M>0. When h=0, M>0
means rho>lambda and k=0 itself is a strict witness. When h>1/2 choose
all P for sufficiently large k=j*d with kp>=W: the equality case of
the displayed identity in Section 4 gives translation excess exactly
W/2=C_*. When h<-1/2 use all N. This proves witness existence for
ALL rewards, without an unproved search-termination assumption.

Enumerate k in A and its count pairs until eta=E/(k+r)>0 is found.
For every pair with k+r>M/eta, (14) gives E/(k+r)<eta. Consequently
all possible maximizing pairs occur in the finite INCLUDED range
(7). Evaluate their exact rates and take the largest, along with mu.
This proves attainment and the strict-branch period assertion. It
also shows why no strict inequality is allowed at the cutoff.

For K=Q(sqrt(2)), arithmetic and signs are exact using rational pairs
and rational square comparisons. The parity search and the finite
length/count enumeration terminate. Formula (7) can be implemented
by comparing the field elements (k+r)*eta and M, retaining equality;
no floating-point floor is required. The output is a field element
and all five closed/open comparisons with z are exact. If r is absent,
(4) already gives finite exact output. Equation (8) follows at once
from (6), mu=lambda and C_*=|h|W. In particular the critical equality
is NOT resolved by numerical sampling or a one-sided strict test.

7. AN EXPLICIT NEW EXACT SLICE OUTSIDE THE TWO ACCEPTED CLASSES

Let s=sqrt(2), and set

 p=s, q=1, R=5/4, W=5/2>L=s+1,
 t_P=s/4, t_N=-1/4, rho=0.

Alice has vertices o,u,v. At o place the two translation loops P,N.
The only other edges are J edges o->u, u->v, v->o. This is a primitive
controller: it is strongly connected and has a loop. The actual
matrices are

 P=[[3s/4, 5/4+3s/4], [5/4-s/4,-s/4]],
 N=[[-3/4,1/2],[3/2,1/4]],
 J=[[5/4,0],[0,5/4]].                                   (15)

Here A is all nonnegative integers, r=3, lambda=mu=0, h=1/4,
C_*=M=5/8. The theorem gives

                 V=1/4-sqrt(2)/10.                    (16)

For a direct finite verification of its maximization, the pairs with
k<=2 have the following rates B_3/(k+3):

 k   a   b       exact rate
 0   0   0       0
 1   1   0       s/16
 1   0   1       -1/16
 2   2   0       1/4-s/10
 2   1   1       (s-1)/20
 2   0   2       -1/10.

For k>=3, (14) bounds the rate by (5/8)/(k+3)<=5/48, strictly below
1/4-s/10: their difference is (35-24s)/240>0, since 35^2>2*24^2.
The PP rate also exceeds s/16, since 20>13s, and exceeds every other
listed rate. These are exact inequalities. No omitted long run can
tie the displayed maximum.

There is a literal physical optimizer from free row zero: first play
the two N loops, then repeat

             P P (o->u:J) (u->v:J) (v->o:J).            (17)

The prefix NN ends with x=-5/4 and m=-7/8. In each period the first P
is uncut and the second P clips strictly by 2s-5/2. The two P gains
sum to G=5/4-s/2. The next THREE original J steps successively send
R to -R to R to -R, with center gain zero. Thus each period has gain G
and duration FIVE, not three. At lengths 2+5j the actual free-terminal
payoff is jG-3/2. All other prefixes differ from their linear target
by a bounded amount; (10) and connectors handle all prescribed starts.

The paired sign class fails because the J directed triangle would
force s(o)=-s(o). The length-cycle condition also fails: its post-J
vertices are {o,u,v}. G_0 is the J triangle, but for EVERY k>=1 the
separate G_k has the sole arc o->u and is nonempty and acyclic. Thus
neither accepted Section 231.2 nor Sections 224--225 applies.

Both orientation sheets are reachable: the J triangle toggles the
sheet at o. On each sheet the translation loops have shifts p,-q of
opposite sign and rational rank two, so the finite-cycle-drift test
of Continuation I Section 97.1 fails. More concretely, choosing the
uncut translation labels from the band [-L/2,L/2) gives the irrational
rotation x->x+p modulo L from zero, with dense and hence infinitely
many reachable phases. The proof of (16) therefore does not silently
assume finite phase exploration or delete the other sheet.

With the same controller and translation parameters but arbitrary
reflection reward, the exact closed onset is rho_c=-5/24, by (8).
At rho=rho_c the value is exactly zero; above it the value is strictly
positive and is attained by an actual eventual physical period. The
all-reward algorithm of Section 6 computes each represented reward
slice, beyond just the explicit rho=0 example.
```

The common hub is a real restriction. The example lies outside both §231.2’s paired-sign class and §§224–225’s separate length-cycle class, retains infinitely many phases and both sheets, and has a five-step physical period. Unrestricted Question 6.1 and Question 6.2 remain open.

## 236. Provenance and verification boundary

Research author: the independently assigned q61 research seat, 12 December 2026. Theory comparisons use immutable `8d87be68f9f2ed17b8799411fafba68c58151c61`. The full supplied proof is retained in the persistent research workspace at `dec12-marginal-and-exact/q61/proof.txt`, SHA-256 `fb7cf97ad286d7a5d292dd1480be81b66314ca3504179bbea251f0a7ee3a6adb`. This is an ordinary analytical Theory result; no Lean/kernel, frozen or full-conjecture acceptance is claimed.  Independently APPROVED in `exact-audit/q61-audit.txt` (SHA-256 `1a53ff570c71016894fc3bdf23d9b7bba7a159107853422f67b6068467b728f4`). Existing manuscript and atom bytes are preserved.

## 追加锚（本行以下为增补区）

## 237. Multiple interface hubs with physical odd clocks and an exact length criterion

This extends §235 to a supplied finite multi-hub decomposition. Original attribution remains Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, §4 equation (6) and Question 6.1 (CC BY 4.0). The original displayed offline quantifier order is retained. Row calculus, sharp allowance, mirror ordering and Boolean length languages are inherited from §§219–225,229,235. The new composition uses even-return hub preservation (E), minimum odd-clock cycle attainability (C), and the length-dependent clock $r(k)$. Literature status is `repo-derived` relative to the inspected Theory pin `3472de2ad6214a9a769b006ce3b4c710349bfa9a`; no external priority is asserted.

**theorem 237.1 (multi-hub exact value, terminating field algorithm and strict fixture).** For the original offline complete two-state Bob game (1), assume the supplied strongly connected translation/reflection decomposition, interchangeable literal $P,N$ edges, $W\ge p+q$, irrational $p/q$, and (E),(C) for every physical excursion and every admitted translation length, exactly as below. All four independent prescribed/free starts have the same optimized limiting value: $\max(\mu,\rho)$ without odd excursions, otherwise $\max(\mu,\sup_{a+b\in\mathcal A}R_{a+b}(a,b))$. The shortest compatible odd duration $r(k)$ retains its original edge count and can vary with $k$. For represented $\mathbb Q(\sqrt2)$ parameters, the finite-prefix/periodic length criterion (19), witness and included cutoff (21) give exact output and all five comparisons. If $V>\mu$, a maximizing physical eventual period exists with at most $2|S|[k+r(k)]$ edges. The specified twelve-vertex controller has $r(k)=3,5,3$ by length residue, original value $1/4-\sqrt2/10$, and a five-edge optimizing period; its lifted orientation period is ten. No periodic attainment of the baseline branch is asserted.

Proof. The complete author argument follows. Only soft prose line breaks have been joined to respect this volume's capacity; every whitespace-delimited token, equation and table is preserved in order. Internal numbering is local to the proof.

```text
MULTIPLE INTERFACE HUBS, ODD EXCURSION CLOCKS, AND FINITE EXACT ARITHMETIC Original Meyerovitch--Young Question 6.1; ordinary mathematical proof 12 December 2026

0. SOURCE, DELIVERABLE, AND PRECISE NEW INFERENCE

The shared Theory was read at the requested immutable commit 3472de2ad6214a9a769b006ce3b4c710349bfa9a in /Users/macstudio/omega/trureturing-source-theories. Its HEAD was exactly that commit. Relevant source is docs/develop/theory/ MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_V.md, especially Sections 219--225, 229--232, and 235--236. Section 235 is the single-hub exact solver identified in the brief as #1300.

Original attribution: Tom Meyerovitch and Aidan Young, Rationality and computability of the covering radius for sofic shifts, arXiv:2603.21449v1, Section 4, equation (6), and Question 6.1 (CC BY 4.0). The cached original excerpts in replay/q61-209/original-excerpts.txt were also read. The displayed original formula places Alice in H and Bob in G; we follow that formula, including its offline quantifier order, rather than the preceding prose's Bob-in-H typo. No fresh literature search is asserted.

NEW INFERENCE PROVED HERE: the single common hub can be replaced by a finite interface S. Even reflection excursions can be eliminated from phase accounting when they return to their starting hub; odd excursions may move between different hubs. A checkable minimum-odd-duration cycle condition makes every sharp count allowance attainable. The shortest usable odd duration r(k) may depend on the translation length k. Its ultimately periodic length language permits a terminating exact field algorithm, including equality. The resulting theorem contains the single-hub theorem as a special case and applies to a concrete genuinely mixed two-hub controller outside the prior single-hub, paired-sign, and native separate-length-cycle hypotheses.

The inherited ingredients are explicitly credited: the physical row calculus and start comparison are Sections 219/229; the sharp allowance, uncut ordering, and mirror are Sections 220/224/229; Boolean length languages and witness cutoffs are Section 225; the even-return accounting and retention of odd excursion duration are Section 235. Their multi-interface composition and length-dependent shortest odd duration are the new implication. This proof is self-contained below. It claims neither an unrestricted solution of Q6.1 nor Lean/kernel acceptance.

1. ORIGINAL PHYSICAL OBJECTS AND THE MULTI-HUB CONDITION

Let p,q,R>0, W=2R>=L=p+q, with p/q irrational. Let t_P,t_N,rho be real. Use exactly the following three matrices, with Bob source in the row and Bob destination in the column:

 Q(d,t) = [[t+d/2,   t+d/2+R],
           [t-d/2+R, t-d/2  ]],
 P=Q(p,t_P), N=Q(-q,t_N),
 J = [[rho+R,rho],[rho,rho+R]].                         (1)

Bob has two vertices and all four edges, including both loops. Each Alice edge has its ORIGINAL duration ONE. Alice chooses her whole legal edge word w before Bob minimizes over all whole responding walks of the same length. Both terminal vertices are free. Alice's initial vertex and Bob's initial vertex may independently be free or prescribed. Let A_n denote the corresponding maximum of these actual offline scores.

Assume Alice's finite primitive directed multigraph is the union of two supplied subgraphs G_T and G_J. Their edge sets partition all edges. All G_J edges carry J. Each directed translation position in G_T admits both P and N, so the two labels are interchangeable at that position. Parallel physical identities may be retained. Both subgraphs are strongly connected and have at least one edge. Their vertex intersection is a nonempty finite set S, the interface hubs. No other vertices or edges occur. In particular every change between translation and reflection edges takes place at a hub in S.

A reflection excursion is a positive-length G_J walk from a hub v to a hub w with no intermediate vertex in S. It may repeat interior vertices. The first finite, structural assumption is

 (E) EVERY EVEN-LENGTH REFLECTION EXCURSION HAS v=w.     (2)

Odd reflection excursions can have arbitrary hub endpoints, including different ones. Interior reflection cycles and unbounded excursion lengths are allowed; (E) quantifies over all excursions, not only simple ones. Write r_vw for the shortest odd reflection excursion from v to w, or infinity if none exists. These are genuine physical lengths.

Let B_k(u,v) say that G_T has a length-k walk from u to v, for u,v in S. For k>=0, define

 r(k) = min { r_vw : u,v,w in S, B_k(u,v), r_vw finite }.
 A = { k>=0 : r(k) is finite }.                         (3)

When k is in A, define a directed graph C_k on S by

 u -> w in C_k  iff some v in S satisfies
                   B_k(u,v) and r_vw=r(k).             (4)

An arc retains a chosen actual length-k translation skeleton and a chosen actual shortest odd reflection excursion. The second assumption is

 (C) EVERY C_k, k in A, CONTAINS A DIRECTED CYCLE.        (5)

Only existence of a cycle is required, not strong connectivity, reciprocity, or the membership of every arc in a cycle. All these conditions, including their universal length quantifiers, are decidable by finite graph calculations, proved in Section 6 below.

Define

 lambda=(q*t_P+p*t_N)/L,       h=(t_P-t_N)/L,
 mu=max(lambda,t_P-p/2,t_N-q/2),
 Cstar=|h|*W if |h|<=1/2, and Cstar=W/2 otherwise.       (6)

For a,b>=0 integers, k=a+b, D=ap-bq, put

 H(a,b)=k*lambda+h*D-(|D|-W)_+/2,
 R_k(a,b)=[H(a,b)+r(k)*rho]/[k+r(k)]  (k in A).         (7)

All durations in (7) are sums of the original physical edge counts. No reflection excursion has been assigned unit duration.

THEOREM 1 (multi-hub exact value). Under (1)--(5), all four independently free/prescribed initial-vertex conventions have a limit A_n/n and have the same value V. If no odd reflection excursion exists, then

                  V=max(mu,rho).                      (8)

Otherwise 0 is in A and

          V=max(mu, sup_{a,b>=0, a+b in A} R_(a+b)(a,b)). (9)

The supremum in (9) includes rho through a=b=0. For represented inputs in K=Q(sqrt(2)), V belongs to K, and there is a terminating algorithm to output it and decide all five comparisons with any represented z in K. If V>mu, some maximizing count pair exists and an actual eventually periodic physical Alice word attains V from every allowed start. A realizing period can have at most

                    2|S|[k+r(k)]                      (10)

original edges. No periodic attainment of mu is asserted.

The conditions include Section 235: for S={o}, every even excursion automatically returns to o, every nonempty C_k has the sole vertex o and a loop, A is precisely the translation-return language, and r(k) is the shortest odd reflection return, independent of k. A shortest odd closed reflection walk cannot be shorter than its shortest odd first-return excursion, so this is the same r as in Section 235.

2. LITERAL OFFLINE BOB, ROWS, AND STARTS

For an incoming Bob row U, the next row after Alice edge e is

             (T_e U)_j=min_i(U_i+M_e(i,j)).             (11)

Induction splitting off Bob's last edge proves that every component is the minimum over all whole responding walks with that final Bob vertex. Taking the minimum of the two components gives the original free-terminal score F(w). Thus (11) is an exact computation of offline Bob, not an online or alternating game. Alice never observes Bob's actual state or response.

Write a finite row as U=(m+x/2,m-x/2), and I=[-R,R]. Direct column minima in (1), on x in I, give

 translation d: x'=clip_I(x+d),
                m'-m=t_d-|x+d-x'|/2;
 J:             x'=-x, m'-m=rho;
 terminal score F=m-|x|/2.                             (12)

The free Bob row is (0,0), so x=0 initially, and all later phases remain in I. Endpoint equality has zero overshoot and is uncut. Every strict clip pays its actual overshoot. A prescribed Bob start uses the singular row (0,infinity) or (infinity,0) only before the first edge; we do not substitute it into (12).

For any nonempty fixed Alice word, start with a free-start minimizing Bob walk and replace just its first edge by the edge from the prescribed Bob vertex to the same first destination. Completeness makes the replacement legal and keeps every subsequent Bob edge. The differences between two entries in the same column of P,N,J have magnitude at most D0=R+max(p,q). Free-start minimization is over more responses. Hence

       0<=F_fixed(w)-F_free(w)<=D0                      (13)

uniformly over all words and lengths. Both prescribed Bob vertices are covered.

Min-plus maps are monotone and commute with adding a common scalar. If finite rows U,V differ in sup norm by at most c, then V-c*1<=U<=V+c*1 componentwise. The same inequalities hold after ANY fixed whole Alice word, as do the corresponding terminal-score bounds. Consequently the score from any fixed virtual row with center zero and phase in I differs from the score from zero by at most R/2, uniformly over all lengths of that word.

The full Alice graph is strongly connected, so a prescribed Alice vertex reaches any desired construction vertex by a fixed legal connector. After that actual connector the Bob row is finite; compare it to the virtual starting row by the preceding nonexpansivity. The connector's original time and gain contribute bounded terms. Together with (13), this transfers every constructed limiting rate to all prescribed/free-start conventions. There is no Bob restart at any hub, block, or excursion boundary.

For orientation bookkeeping, sigma=(-1)^(number of J edges read) and y=sigma*x retain BOTH sheets. A J edge flips sigma and x and fixes y. A reflection excursion of length ell fixes x when ell is even and negates x when ell is odd, adding exactly ell*rho to m. No sheet is deleted by the graph tests or constructions below.

3. THE SHARP TRANSLATION ALLOWANCE AND ITS PHYSICAL REALIZATION

For a translation word with counts a,b, length k, input x and output y, let z_i be its signed clipping corrections and S_abs=sum_i |z_i|. Its center gain g satisfies

 g=k*lambda+h*D-S_abs/2,
 sum_i z_i=D-(y-x),
 S_abs>=|D-(y-x)|>=(|D|-W)_+.                           (14)

Thus g<=H(a,b). Also, for any translation skeleton and ANY incoming phase in I,

                   g<=k*mu+Cstar.                     (15)

For |h|<=1/2, mu=lambda, and hD-(|D|-W)_+/2<=|h|W. For h>1/2 put c=h-1/2. Then mu=lambda+c*p and

 H-k*mu=-c*L*b+[D-(|D|-W)_+]/2<=W/2.

For h<-1/2 reflect D and interchange p,q,a,b. This proves (15) for all rewards, including h=+/-1/2.

We next explain why any counts on any prescribed length-k translation skeleton can attain the allowance as an odd-reflected block rate. The uncut guards [-R,R-p] and [q-R,R] cover I, because W>=p+q. While both letter types remain, select a remaining uncut-enabled letter. Once one type is exhausted, use the remaining monotone tail. All letters are legal on the prescribed skeleton, by interchangeability. For any initial x, this ordering ends at clip_I(x+D), with absolute overshoot exactly dist(x+D,I). To verify the last assertion, no clip occurs while both types remain. At the start of the final monotone tail its formal endpoint is still x+D; the tail projects that endpoint and pays exactly its distance from I.

If |D|<=W, take x0=-R for D>=0 and x0=R for D<0. This ordering u is completely uncut. After an odd J excursion the phase is the negative of its final phase. On the next length-k skeleton use the REVERSE LETTER ORDER reverse(u), without exchanging the letters. If u has phases x_i=x_(i-1)+d_i, then d_i takes -x_i to -x_(i-1). Thus the reversed order follows the negative reversed phase sequence, uncut, and the next odd excursion returns to x0. Each block has gain H(a,b)+r(k)*rho.

If D>W, start at -R. The ordering ends at R with overshoot D-W. An odd excursion returns to -R. If D<-W, start at R and use the reflected argument. Every block again has exactly the gain in (7). Closed contacts D=+/-W are in the uncut case. Empty translations are permitted.

For k in A choose a SIMPLE directed cycle in C_k. On each cycle arc use its retained length-k skeleton and length-r(k) odd excursion. For |D|<=W use u and reverse(u) alternately around the cycle, traversing the cycle twice if its number of arcs is odd. The same word orders are admissible on every skeleton: no reverse graph edge is needed. Both the physical phase and Alice vertex close. For |D|>W every arc uses its appropriate endpoint-return block, so one cycle suffices. The case k=0 similarly repeats an odd reflection cycle twice if needed. All these physical periods have rate R_k(a,b) and obey (10).

This is the exact place where (C) is used. A lone admissible transition between different hubs would not suffice. Sections 2's virtual-row comparison and actual connectors transfer the rates to actual starts. Every unfinished period has bounded duration and score error, so the constructed lower rate holds at EVERY sufficiently large horizon.

4. THE BASELINES AND A WORDWISE UPPER BOUND

Follow any translation cycle indefinitely. All P labels eventually saturate at R and attain t_P-p/2 per original step. All N labels attain t_N-q/2. To attain lambda, use at each skeleton position the uncut rotation on [-L/2,L/2): choose P when x<L/2-p, N otherwise. Its phase map is addition of p modulo L, inside I. Its center gain over k steps is k*lambda+h*(x_k-x0). The terminal correction is bounded at all intervening physical horizons. Thus the three terms of mu are lower rates. Any reflection cycle has rate rho. Sections 2's comparisons transfer these lower rates to every start.

Suppose first that odd reflection excursions exist, and let Vstar be the right side of (9). Then Vstar>=mu. Also 0 is in A (choose the start of any odd excursion), and its k=0 rate is rho; therefore Vstar>=rho. The lower constructions in Section 3 give V>=Vstar in the sense of lower limiting optimized scores.

Now fix ANY original Alice word from the actual zero Bob row. Consider its first and last visits to S. The prefix before the first visit and the suffix after the last visit, if present, are each of a single type: edge types can change only in S. A translation boundary piece of length ell has gain <=ell*mu+Cstar; a reflection boundary piece has gain exactly ell*rho. If the word never visits S, the entire word is such a single-type piece, and the same bound suffices.

In the middle, decompose every reflection portion at its visits to S into reflection excursions. For ACCOUNTING ONLY delete every even excursion. By (E) it returns to the very same Alice hub; by (12) it fixes the Bob phase. Thus it can be deleted without changing any remaining phase or the legality of concatenated translation skeletons. Its center gain ell*rho and its ORIGINAL ell units of time are recorded separately. They are bounded by ell*Vstar. This is not a physical acceleration of an Alice walk or a Bob restart.

In the remaining middle word, group all translations preceding each successive odd excursion. Each such group is a legal G_T skeleton from some u in S to some v in S, followed by an actual odd excursion from v to w. Let its translation length be k, its counts a,b, and the actual odd length ell. By definition k is in A and

                    ell>=r_vw>=r(k).

Its center gain is bounded by

 H(a,b)+ell*rho
 =H(a,b)+r(k)*rho+[ell-r(k)]*rho
 <=[k+r(k)]*Vstar+[ell-r(k)]*Vstar
 =[k+ell]*Vstar.                                      (16)

All lengths in this inequality are original edge counts. The candidate shortest excursion need not have the same endpoints as the current one; it supplies a UNIVERSAL NUMERICAL bound, while (C) separately supplies a legal attaining cycle. No nonexistent connector is inserted into the current word.

After the last odd excursion, the remaining concatenated translations have gain <=their length*mu+Cstar. Together with at most two boundary pieces, (15)--(16) and the accounted even lengths give

                  F(w)<=|w|*Vstar+3*Cstar.              (17)

The free-terminal correction -|x|/2 is nonpositive. The bound is uniform in Alice's start, phases, both orientation sheets, and every strict clip. Prescribed Bob starts add at most D0 by (13).

If no odd excursion exists, all middle reflection excursions are even and return to their start hub. After their accounting deletion the middle translations concatenate into one legal T word. The same argument gives (17) with Vstar=max(mu,rho). Its two baseline lower bounds prove (8).

For (9), every rate in the supremum is a physical lower rate and mu is a lower rate. Therefore the liminf of A_n/n is at least their supremum Vstar. Equation (17) puts the limsup at most Vstar. This proves existence of the optimized limits and all four start claims, without assuming periodic attainment or existence of an optimizer.

5. WHY MULTIPLE SHORTEST CLOCKS STILL GIVE A FINITE EXACT ALGORITHM

For each k in A and count pair, write the excess above mu as

 E_k(a,b)=H(a,b)+r(k)*rho-[k+r(k)]*mu,
 M_r=r*(rho-mu)+Cstar.

Equation (15) implies the uniform bound

                        E_k(a,b)<=M_(r(k)).            (18)

The graph calculation in Section 6 gives explicit integers K0>=0, d>=1 such that the entire data r(k), C_k, and membership k in A are periodic with period d for k>=K0. Infinity is included as a possible value of r(k). All finitely many k<K0 are evaluated directly, with their finitely many count pairs.

CLAIM: on each active infinite progression k=c+jd with fixed finite r(k)=r, a strict excess witness E_k(a,b)>0 exists if and only if M_r>0. The necessity follows from (18). For sufficiency:

(i) If 0<|h|<=1/2, mu=lambda. The residues -k*q modulo L are dense along this progression because d*q/L is irrational. For arbitrarily large admissible k, choose an integer a with D=aL-kq approaching sign(h)*W from INSIDE [-W,W]. Density modulo L allows this near the chosen real target, not only in [0,L). Since a=k*q/L+O(1), eventually 0<=a<=k; put b=k-a. Then H-k*mu=hD approaches |h|W=Cstar, so E_k approaches M_r>0.

(ii) If h=0, mu=lambda and M_r=r*(rho-lambda). Choose sufficiently large k in the progression and the integer a for which D=aL-kq is in [0,L). It satisfies 0<=a<=k for large k, and |D|<=W. Thus H=k*lambda and E_k=M_r>0 exactly.

(iii) If h>1/2, take a=k,b=0 for sufficiently large k with kp>=W. The identity proving (15) gives H-k*mu=W/2=Cstar exactly. Thus E_k=M_r>0. If h<-1/2, take a=0,b=k and argue symmetrically.

This proves the claim for every reward, including the slope endpoints. Density here is only the elementary density of an irrational rotation; it is not a finite-state phase assumption or a numerically inferred termination statement.

Consequently V=mu is decided by the following FINITE, CLOSED criterion:

 * for every admitted k<K0 and every one of its count pairs, E_k<=0;
 * for every active periodic residue class, its M_r<=0.             (19)

If (19) holds, (18) excludes all other positive excesses. If it fails, either an explicit finite count pair or the proved progression claim gives a strict witness. Enumerating admitted lengths and their counts therefore terminates with some

                  eta=E_k(a,b)/[k+r(k)]>0.              (20)

Let M be the largest M_r over ALL finite values r(k) appearing in the finite prefix or periodic table. This is a finite maximum. In the strict case M>0. Equation (18) gives for every candidate

             E_k/[k+r(k)] <= M/[k+r(k)].

Hence if k+r(k)>M/eta, that candidate is strictly worse than the already witnessed rate mu+eta. It suffices to evaluate precisely the finite range

                    [k+r(k)]*eta<=M.                  (21)

The boundary equality is INCLUDED. Taking the largest rate in (21) and mu proves both attainment and a finite exact output procedure. Section 3 then gives a maximizing actual physical period with (10).

No odd excursion is a separate finite branch with output max(mu,rho). For odd excursions the k=0 candidate ensures that rho is included in (19)--(21), even when rho>mu. No separate rho case is lost.

All field operations and comparisons in represented Q(sqrt(2)) are exact. For a+b*sqrt(2), its sign is decided by rational signs and a rational square comparison when the summands oppose. Rates divide by positive integers, and (21) is implemented as a field comparison, without a floating-point floor. Thus equality, closed onset, and all five comparisons against a represented z are decided. The output belongs to the input field: either a baseline or one of finitely many field rates. This completes the arithmetic part of Theorem 1.

6. DECIDABILITY OF THE MULTI-HUB HYPOTHESES

All supplied decomposition, interchangeability, connectivity, and primitivity conditions are finite graph checks. Here is an explicit way to handle the unbounded excursion and translation lengths.

For each reflection start hub v, use the finite parity graph of reflection vertices and a bit epsilon. Every J edge flips epsilon. Stop a path when it first enters any hub in S. Equivalently use a fresh source for v, two copies of each interior vertex, and terminal sinks (w,epsilon) at the hubs. There are no outgoing edges at these sinks. Positive first-return walks, including direct J edges, are therefore represented exactly. Ordinary finite reachability detects an even sink (w,0) for w!=v; such a sink exists exactly when (E) fails. Breadth-first shortest paths to odd sinks give all finite r_vw and retain actual excursion edge identities. Interior loops cause no problem: reachability is finite even if the set of excursions is infinite. If every odd sink is unreachable, use (8).

Let T be the finite Boolean adjacency matrix of G_T. Generate T^0,T^1,... until the first repeated matrix. There are finitely many Boolean matrices, and right multiplication by T is deterministic. If T^i=T^j with i<j, then T^(i+l)=T^(j+l) for every l>=0. Set K0=i and d=j-i. From the S-by-S restriction of each power and the already computed finite matrix (r_vw), compute (3)--(4). This gives the full finite-prefix/periodic table. A finite directed-cycle test for each distinct C_k decides (C) for EVERY k, not a bounded sample. The minimum r(k) can change between residues, and this is retained.

If odd excursions exist, A is unbounded. Choose a hub v that starts an odd excursion. Strong connectivity of G_T gives a positive translation return of some length b at v. Then k=jb admits that odd excursion for every j>=0. Thus the periodic analysis is meaningful; the algorithm never presumes an infinite language without evidence. These constructions prove every finite decidability assertion used above and finish the proof of Theorem 1.

7. A GENUINE TWO-HUB FIXTURE WITH r(k)=3,5,3 BY LENGTH RESIDUE

Let s=sqrt(2) and set

 p=s, q=1, R=5/4, W=5/2>L=s+1,
 t_P=s/4, t_N=-1/4, rho=0.

Then lambda=mu=0, h=1/4, Cstar=5/8. The actual matrices are

 P=[[3s/4, 5/4+3s/4], [5/4-s/4,-s/4]],
 N=[[-3/4,1/2],[3/2,1/4]],
 J=[[5/4,0],[0,5/4]].                                  (22)

Alice's translation graph is the directed triangle

                   A -> B -> C -> A,

with both P,N labels at EACH of these three directed positions. The interface is S={A,B}. Reflection edges form exactly four internally disjoint corridors, all their edges carrying J:

       A -> a1 -> a2 -> A                    length 3,
       A -> b1 -> b2 -> B                    length 3,
       B -> c1 -> c2 -> c3 -> c4 -> A        length 5,
       B -> e -> B                          length 2.  (23)

The names A,B,C,a1,a2,b1,b2,c1,c2,c3,c4,e denote distinct vertices (there are TWELVE vertices). G_T and G_J are strongly connected on their own vertex sets. The full graph is strongly connected and has cycles of lengths 3 and 2, so it is primitive. Every reflection excursion is exactly one of (23). The only even one returns to B; therefore (E) holds.

The finite odd-excursion matrix has r_AA=r_AB=3, r_BA=5, and r_BB=infinity. The Boolean translation powers have period three starting at zero. Consequently the COMPLETE length table is

 k mod 3   r(k)       arcs of C_k                 retained cycle
    0        3       A->A, A->B                    A->A
    1        5       A->A                          A->A
    2        3       B->A, B->B                    B->B.             (24)

Thus (C) holds, and A consists of ALL nonnegative integers. In the second row the macro is A --one translation--> B --five J--> A; in the third it is B --two translations--> A --three J--> B. These use different actual endpoint hubs and different native clocks.

THEOREM 2 (explicit exact original value). For this twelve-vertex Alice controller and the complete two-state offline Bob in (22), with all four initial conventions,

                     V=1/4-sqrt(2)/10.                 (25)

Proof. For k<=2, the candidate rates from Theorem 1 are

 k   a   b   r(k)             R_k(a,b)
 0   0   0     3                0
 1   1   0     5                s/24
 1   0   1     5               -1/24
 2   2   0     3                1/4-s/10
 2   1   1     3                (s-1)/20
 2   0   2     3               -1/10.

For every k>=3, (18) and r(k)>=3 bound the rate above by (5/8)/(k+3)<=5/48. This is strictly below the PP candidate, since

  (1/4-s/10)-5/48=(35-24s)/240>0

by 35^2>2*24^2. Also

  (1/4-s/10)-s/24=(30-17s)/120>0,
  (1/4-s/10)-(s-1)/20=(6-3s)/20>0.

The PP candidate is positive and exceeds the other nonpositive rates. These exact inequalities prove that it is the unique maximizing count pair. No unexamined long length can tie or exceed it.

Here is an ACTUAL original offline optimizing word, not only a virtual row computation. Start Alice at B and Bob freely at row zero. First use N on B->C->A->B. The actual phase becomes -5/4 and the center becomes -13/8. Then repeat the FIVE physical edges

        B --P--> C --P--> A --J--> b1 --J--> b2 --J--> B.           (26)

The first P is uncut. The second P clips by exactly 2s-5/2>0, ending at R; the translation center gain is G=5/4-s/2. The three separate J edges send R to -R to R to -R, adding zero center gain. Thus (26) returns the phase to -R and the Alice vertex to B, with gain G and native duration FIVE. At lengths 3+5j the actual whole-word free-terminal Bob minimum is exactly

                          j*G-9/4.                    (27)

This follows from (11)--(12), including the scalar score of the prefix. Bounded unfinished periods give the rate G/5 at every large horizon. Equations (13), actual Alice connectors, and nonexpansivity transfer it to either prescribed initial vertex for either player. This proves (25) in the original objects. End of proof.

8. WHY THIS IS OUTSIDE THE THREE PREVIOUS SUFFICIENT CLASSES

(a) It is not a single-hub decomposition of this controller. Both A and B have incoming and outgoing translation and reflection edges. Any partition by these literal edge types has interface containing both vertices. In (26), the useful translation part has length TWO and travels from B to A; it is not a translation return to one hub. Translation closed walks at either hub have lengths divisible by three. Any single-hub restriction retaining these edge types has nonempty translation-return length at least three and odd reflection return length at least three. Its nonempty count rates are therefore at most 5/48, and its baselines are zero. A restriction without odd returns also has value zero. Thus no such single-hub restriction recovers (25). This is a strict mathematical gain from moving hubs, not only inserting unused extra vertices into the earlier example.

(b) The native post-J separate-length-cycle condition of Section 224 fails. For every positive k, a post-J vertex can take k translations only if it is A or B. Every physical J edge leaving a hub ends in a reflection-interior vertex, and no such interior vertex has a translation edge. The positive-k post-J graph has arcs only from hubs to interiors and is nonempty and acyclic. For k=1, for example, the arcs from A terminate at c1 or e. Hence Section 224 does not apply. Grouping the J corridors and KEEPING their length-dependent durations (24) is essential to the new proof.

(c) The paired-sign certificate of Section 231.2 fails. All translation endpoints A,B,C would have to be assigned sign +. The length-three reflection corridor A->b1->b2->B would force opposite signs at A,B. The reflection triangle at A supplies a second immediate contradiction. The mixed orientations cannot be removed by a consistent vertex sign.

Both orientation sheets are actually reachable. The three-J loop at A changes the orientation sheet at the SAME Alice vertex. Translation walks reach both other triangle vertices without changing the sheet. In the optimizer (26), every physical period contains an odd number of J edges and toggles the sheet; traversing it twice closes also the lifted sheet. Its original phase and Alice vertex already close after five edges. Neither clock is mistaken for one macro step.

The phase space is infinite, not a disguised finite reachable-state example. Follow the translation triangle with the uncut irrational rotation in the centered width-L band. At each of A,B,C its phase subsequence is dense, because the return rotation is by 3p modulo L and 3p/L is irrational. The other sheet is reached by the J triangle and admits the same construction. Thus rational rank two and both orientation sheets are genuinely present.

9. VERIFICATION AND SCOPE

The companion replay.py in this same research directory checks the example with exact integer-pair Q(sqrt(2)) arithmetic. Its literal matrix dynamic program computes the original whole-word minimum; at short horizons an independent enumeration of ALL complete Bob walks checks that minimum for each free or prescribed start. It also checks (12), (13), the full period-three table (24), the exact finite rate inequalities, the wordwise upper bound (17) on sampled words, and the actual preparation and optimizer (27). Finite replay supports the example; the all-length proof and termination are the arguments above, not inferred from the replay.

Assumptions (E) and (C) are substantive. If an even reflection excursion ends at a different hub, removing it changes the Alice location, so the translation concatenation in Section 4 is no longer legal. If a minimum-clock graph C_k is acyclic, an admissible block upper bound need not occur on a repeatable controller cycle. Theorem 1 asserts nothing for either failure and no impossibility for solving it by another method. No arbitrary-controller phase finiteness, universal periodic attainment, unrestricted field-membership claim, or general Q6.1/Q6.2 solution is inferred.

All research files were written only in this assigned persistent research directory, apart from the explicitly required runner result envelope and sentinel. The shared repositories were read only. No Lean, repository mutation, extra Oracle, or delegated research seat was used.
```

## 238. Exact replay, attribution and unresolved controllers

The Q6.1 research author supplied the proof and exact integer-pair replay. The publication seat reran `python3 ../q61/replay.py` successfully and compared its parsed output exactly with the author's `replay-result.json`. Arithmetic uses integer pairs for $(a+b\sqrt2)/8$ and rational-square sign tests, with no floating decisions. Replay checks all 4,912 Alice words through horizon seven over all twelve starts; for 948 short words it independently enumerates 44,188 complete offline Bob walks, and it checks 9,824 fixed-start comparisons, all three rows of the clock table, 861 exact count candidates through length forty, and 500 five-edge optimizer periods through native horizon 2,503. The exact whole-word score at length $3+5j$ is $j(5/4-\sqrt2/2)-9/4$. The all-length bound and algorithmic termination are proved above rather than inferred from finite replay. Exact author source, runnable replay and execution output are preserved in the persistent research directory with hashes below.

Conditions (E) and (C) remain substantive: removing an even excursion that changes hubs would destroy legal translation concatenation; an acyclic minimum-clock graph would not certify attainability. Original edge durations, literal offline Bob minimization, both orientation sheets, and the all-length rather than sampled length criterion are part of the statement. Arbitrary controllers, unrestricted Q6.1/Q6.2, and general periodic attainment remain open. This is ordinary analytical publication, with no Lean/kernel or frozen acceptance. Targets are additive to [Requests #1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930).

Author/replay input `proof.txt`: SHA-256 `9095f27253d5855414691c91e8f8aa8a1a610ac62be1c512b8961b51843abe56`.

Author/replay input `replay.py`: SHA-256 `7cd52bcc1df0f6378ddf9463b14ffec275070870f1f33fbb052a7f2a6d1719d4`.

Author/replay input `q61-replay.json`: SHA-256 `9a3fe8d4b6d0191e759e96bc8d90c26c7d0f0cdc1252311c5bb64f2eb44f77b0`.

Independent ordinary-mathematical audit `other-audit/q61-audit.txt`: SHA-256 `6f86012ceb17c6077911b7abffaac25bf924c8f0b0299a6565cb58284aa6074b`. The audit approves its stated conditional scope and requires preservation of the displayed hypotheses.

## 追加锚（本行以下为增补区）

## 239. Physical even excursions between different interface hubs

Use the original offline game of Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, §4 equation (6) and Question 6.1 (CC BY 4.0). Alice fixes her whole length-$n$ walk before Bob minimizes over all whole responding walks; both terminal vertices are free. The displayed formula places Alice in $H$ and Bob in $G$. Continue §237's supplied decomposition into strongly connected $G_T,G_J$, with nonempty hub set $S=V_T\cap V_J$, no other vertices or edges, and primitive union. Every physical edge has duration one; $G_J$ edges carry $J$, and each $G_T$ position permits both $P,N$. Bob has two vertices and all four transitions. In the notation of §§235,237,

$$
Q(d,t)=\begin{pmatrix}t+d/2&t+d/2+R\\t-d/2+R&t-d/2\end{pmatrix},\quad P=Q(p,t_P),\quad N=Q(-q,t_N),\quad J=\begin{pmatrix}\rho+R&\rho\\\rho&\rho+R\end{pmatrix},
$$

where $p,q,R>0$, $W=2R\ge L=p+q$ and $p/q$ is irrational. Put

$$
\lambda=\frac{qt_P+pt_N}{L},\quad h=\frac{t_P-t_N}{L},\quad\mu=\max\{\lambda,t_P-p/2,t_N-q/2\},\quad C_* =\begin{cases}|h|W,&|h|\le1/2,\\W/2,&|h|>1/2,\end{cases}\quad H(a,b)=(a+b)\lambda+h(ap-bq)-\tfrac12(|ap-bq|-W)_+.
$$

A reflection excursion is a positive-length first return to $S$ in $G_J$, with no interior hub. At either parity its endpoint may differ from its start: §237's even-return condition (E) is removed. A clock block from $u$ to $w$ consists of translations and even reflection excursions in any legal order, followed by one final odd reflection excursion to $w$. The prefix may be empty. Let $r_{uw}(k)$ be its minimum total number of reflection edges with exactly $k$ translations, or $\infty$ if absent; let $r(k)=\min_{u,w\in S}r_{uw}(k)$ and $\mathcal A=\{k\ge0:r(k)<\infty\}$. For each $k\in\mathcal A$, form $C_k$ on $S$ with $u\to w$ exactly when $r_{uw}(k)=r(k)$. Retain the all-length condition that every such $C_k$ contains a directed cycle. Thus $r(k)$ charges every even and odd reflection edge, including the even motion between distinct hubs.

**theorem 239.1 (cross-hub even-clock value and finite exact algorithm).** Under these hypotheses, all four independently free/prescribed Alice and Bob start conventions have the same optimized limit. If no odd reflection excursion exists it is $V=\max\{\mu,\rho\}$; otherwise

$$
V=\max\left\{\mu,\sup_{\substack{a,b\in\mathbb Z_{\ge0}\\a+b\in\mathcal A}}\frac{H(a,b)+r(a+b)\rho}{a+b+r(a+b)}\right\}.
$$

The structural hypotheses, clock data and all-length cycle condition are decidable. For represented parameters in $K=\mathbb Q(\sqrt2)$, $V\in K$, its exact value and all five comparisons with any represented $z\in K$ are computable in finite time, including equality. If $V>\mu$, an eventually periodic physical optimizer exists from every permitted start, with a realizing period at most $2|S|[k+r(k)]$ edges at a maximizing length $k$. No periodic attainment of the baseline branch is asserted. The five-vertex controller specified below violates (E) and has exact value $\sqrt2/8$.

Proof. First compute the shortest positive even and odd first-return lengths $e_{vw},o_{vw}$ by breadth-first search in the parity lift of $G_J$: start with an edge out of $v$, forbid interior hubs and stop at the first hub. Keep physical representatives, allowing $\infty$ for absent excursions. In a finite weighted graph retain ordinary $G_T$ vertices and translation edges of translation count one and reflection cost zero. Add each finite even macro $v\to w$ with count zero and cost $e_{vw}$, and each finite odd macro $v\to w_{\rm term}$ with count zero and cost $o_{vw}$; terminal copies have no outgoing edges. Its paths encode clock blocks exactly. Replacing an excursion by its shortest representative preserves endpoints, parity and translation count, and minimizes its true elapsed reflection time.

Let $d$ be the period of the strongly connected $G_T$. The gcd of closed translation lengths at every vertex is $d$: transport a closed walk between vertices by fixed walks in both directions and subtract the length of the transport round trip. At each vertex all sufficiently large multiples of $d$ are closed-walk lengths, effectively. Indeed enumerate finitely many returns with gcd $d$, divide their lengths by $d$, choose one generator $b$, and find nonnegative combinations representing all residues modulo $b$. Such representatives exist because these residues generate the whole finite group and negative coefficients can be replaced modulo $b$. Every sufficiently large integer is one representative plus a nonnegative multiple of $b$.

Augment the weighted graph by translation count modulo $d$ and a bit recording whether any translation was used. A finite nonnegative-cost shortest-path calculation gives, for each $u,w$ and residue, the minimum reflection cost among paths with bit one, together with a witness having $k_0>0$ translations. Insert at a translation edge's source a closed $G_T$ walk. Every sufficiently large $k\equiv k_0\pmod d$ then realizes the same cost; every competitor in that residue has at least this minimum cost. Unreachable entries admit no positive-$k$ path. Consequently every $r_{uw}(k)$, and hence $r(k)$ and the entire graph $C_k$, is exactly periodic after an effective finite prefix, with period $d$. Compute the prefix, including $k=0$, by the same shortest-path calculation with actual translation count bounded by the required $k$. This decides the cycle condition at every length and retains physical witnesses.

For the value, write Bob's finite incoming row as $(c+x/2,c-x/2)$ with $x\in[-R,R]$. The exact offline min-plus recursion gives, on a translation of displacement $d_i\in\{p,-q\}$, $x'=\operatorname{clip}_{[-R,R]}(x+d_i)$ and center gain $t_i-|x+d_i-x'|/2$; on each $J$, $x'=-x$ and the gain is $\rho$. The terminal score is $c-|x|/2$. Thus an even excursion preserves phase and contributes its full length times $\rho$, regardless of its hub endpoint; the final odd excursion negates phase. Along any clock block its translation labels obey precisely the pure translation recursion, without deleting the intervening physical edges. The inherited sharp allowance of §§224,229,237 is $H(a,b)$, with $H(a,b)-(a+b)\mu\le C_*$.

For each arc of a simple cycle in $C_k$, use a minimum physical block and assign its translation labels in the inherited sharp ordering; interchangeability permits this on every actual translation position. If $|ap-bq|\le W$, the uncut ordering and its reverse alternate on mirrored phases, so two laps close phase and vertex. If $|ap-bq|>W$, the uncut guard followed by a monotone tail pays exactly $|ap-bq|-W$; the final odd excursion resets the endpoint phase, so one lap suffices. Every block gains $H(a,b)+r(k)\rho$ in $k+r(k)$ original steps. This realizes the displayed rates with the claimed period bound. The pure translation rotation and saturated one-sign words supply $\mu$, and pure reflection cycles supply $\rho$. When an odd excursion exists, $0\in\mathcal A$ and its rate is $\rho$, so the displayed $V$ includes this baseline.

Conversely, outside the first and last visits to $S$ any Alice word has pure translation or reflection boundary pieces. Split the middle at consecutive odd excursions. A completed block with $k$ translations and $j$ actual reflections has $j\ge r(k)$ and center gain at most $H(a,b)+j\rho$. Since $V\ge\rho$,

$$
H(a,b)+j\rho\le(k+r(k))V+(j-r(k))\rho\le(k+j)V.
$$

The unfinished middle has only translations and even excursions, so its gain is at most $k\mu+C_*+j\rho$. Each pure boundary piece costs at most one further $C_*$ above its length times $V$; the free terminal correction is nonpositive. This bounds every horizon by $nV+3C_*$. With no odd excursions the same argument uses $V=\max\{\mu,\rho\}$. Nonexpansivity of min-plus row maps compares virtual phases to the literal zero row by a bounded amount. Completeness of Bob's graph changes a prescribed Bob start by at most $R+\max\{p,q\}$ through first-edge replacement; fixed Alice connectors change total time and gain by bounded amounts. These are the inherited row comparisons, with no restart at any hub. The constructed lower rates hold at every sufficiently large horizon, so all stated limits and start conventions follow. Both orientation sheets remain: an odd excursion reverses the sheet even when the phase and physical Alice vertex close.

For exact computation, write $M_r=C_*+r(\rho-\mu)$. On each active eventual residue progression with constant clock $r$, the supremum of $H(a,b)-k\mu$ approaches $C_*$ along an unbounded subsequence: for $0<|h|\le1/2$ use density of $-kq$ modulo $L$ toward the maximizing uncut endpoint; for $h=0$ use an interior uncut displacement; for $|h|>1/2$ use a sufficiently long all-one-sign word. Thus that progression has a strict rate above $\mu$ exactly when $M_r>0$, with equality giving no strict rate. Check every count pair in the finite prefix as well. These finite tests decide $V=\mu$. If strictness holds, enumeration reaches an actual witness of rate $\mu+\eta$, $\eta>0$. Let $M$ be the maximum $M_r$ over the finitely many admitted clock values. Every candidate beating or tying the witness satisfies the inclusive exact cutoff

$$
(k+r(k))\eta\le M.
$$

Enumerate this finite set and return its maximum with the baselines. Field signs use rational signs and rational-square comparisons; do not replace the cutoff or a closed threshold by a floating-point floor. The no-odd branch is already a field maximum. This proves termination, field membership and every closed comparison.

For the strict example let $G_T$ be $u\to v\to b\to c\to u$, every position permitting $P,N$. Let $G_J$ have exactly $u\to v$, $v\to u$, $u\to x$, $v\to x$, $x\to u$, $x\to v$, with $x$ the fifth vertex. Both subgraphs are strongly connected, $S=\{u,v\}$, and length-two and length-three returns at $u$ make the union primitive. The even excursion $u\to x\to v$ violates (E). Odd first returns have length one and switch hubs; shortest even cross-hub returns have length two. For $k\equiv0,1,3\pmod4$, $r(k)=1$: residue zero gives a hub-switch cycle in $C_k$, while residues one and three give loops. Residue two has no pure translation path between hubs, so cost one is impossible. The path consisting of $u\to v$ in $G_T$, $v\to x\to u$ in $G_J$, $u\to v$ in $G_T$ and final $v\to u$ in $G_J$ has two translations and three reflections and closes at $u$. Inserting full translation rounds gives $r(k)=3$ and a loop for every $k\equiv2\pmod4$. Hence every $C_k$ contains a cycle, and this residue physically requires even cross-hub motion. Only the scalar clock table is periodic from zero: $C_2$ has just the $u$ loop, whereas $C_6$ has both hub loops. The full graph table retains the finite prefix proved above.

Take $p=\sqrt2$, $q=1$, $W=p+q$, $h=1/4$, $t_P=p/4$, $t_N=-1/4$ and $\rho=0$. Then $\lambda=\mu=0$ and $C_*=(p+q)/4$. At $k=1$ the $P$ block has rate $p/8$, whereas the $N$ block is negative; at $k=0$ the rate is zero. For $k=2$ all rates are at most $C_*/5<p/8$, and for $k\ge3$ at most $C_*/4<p/8$, since $p>q$. Repeating the physical two-edge word $PJ$ on $u\to v\to u$ attains $V=\sqrt2/8$: it closes at the virtual phase $-p/2$. From the actual zero row, the first $PJ$ reaches $x=-R,c=q/4$, after which $PJPJ$ closes phase and orientation and gains $p/2$ in four edges. The free-terminal score at length $2+4j$ is exactly $jp/2-p/4$. Even cross-hub motion adds an entire residue of feasible clocks, rather than being assigned zero elapsed time. $\square$

**corollary 239.2 (a strict physical even-clock value separator).** There are primitive thirteen- and twelve-vertex Alice controllers with the same original weights whose offline values, under all four start conventions, are respectively $11/28$ and $3/8$. The smaller controller is obtained by deleting one two-edge even cross-hub reflection path and its single interior vertex. Thus retaining that physical route increases the value by exactly $1/56$.

Proof. In both controllers $G_T$ is $u\to v\to b\to c\to u$, with both $P,N$ at every position. In the larger $G_J$ take internally disjoint paths $A:u\to a_1\to a_2\to v$, $B:v\to d_1\to d_2\to u$, $E:v\to e\to u$, and $L:u\to f_1\to f_2\to f_3\to f_4\to u$. All nine internal vertices are new, and every reflection edge has label $J$. Delete $E$ and $e$ for the smaller graph. In either graph both supplied subgraphs are strongly connected, their intersection is exactly $\{u,v\}$, and the translation round of length four and retained reflection loop of length five at $u$ make their strongly connected union primitive. Bob's complete two-state graph is primitive too. These displayed paths are exactly the reflection first returns: each interior vertex has only its next reflection edge.

Set $p=3$, $q=\sqrt2$, $R=3$, $W=6$, $t_P=3/4$, $t_N=-\sqrt2/4$, and $\rho=1/4$. Thus $p/q$ is irrational, $W\ge p+q$, $\lambda=\mu=0$, $h=1/4$ and $C_*=3/2$. In the original Bob source-row/destination-column convention the weights are exactly

$$
P=\begin{pmatrix}9/4&21/4\\9/4&-3/4\end{pmatrix},\quad N=\begin{pmatrix}-3\sqrt2/4&3-3\sqrt2/4\\3+\sqrt2/4&\sqrt2/4\end{pmatrix},\quad J=\begin{pmatrix}13/4&1/4\\1/4&13/4\end{pmatrix}.
$$

For every $k\ge0$ of residue $0,1,3$ modulo four, a pure translation skeleton followed by $A$ or $B$ gives $r(k)=3$. The minimum-clock arcs contain respectively the two-arc cycle $u\leftrightarrow v$, a loop at $u$, and a loop at $v$. For residue two no pure translation skeleton joins hubs, so every block needs an even excursion of cost at least two as well as a terminal odd excursion of cost at least three. The path $u\xrightarrow{T}v\xrightarrow{E}u\xrightarrow{T}v\xrightarrow{B}u$, with full translation rounds inserted initially, realizes $r(k)=5$ and a minimum-clock loop at $u$ for every such $k$. This proves the all-length cycle condition, including $k=0$. After deletion, residue two is impossible, while the other three residues and their minimum-clock cycles remain unchanged with $r(k)=3$.

For $D=3a-b\sqrt2$ the translation allowance is $H(a,b)=D/4-(|D|-6)_+/2\le3/2$. In the larger graph, $k=0$ gives rate $1/4$, $k=1$ gives at most $3/8$, and $k=2$ gives at most $(3/2+5/4)/7=11/28$, with equality at $(a,b)=(2,0)$. For every $k\ge3$, with $r=r(k)\ge3$,

$$
H+r/4-(k+r)\frac{11}{28}\le\frac32-\frac{11k+4r}{28}\le-\frac3{28}<0.
$$

In the smaller graph $k=0$ again gives $1/4$, $k=1$ gives $3/8$, and every other admitted count has $k\ge3$, so $(H+3/4)/(k+3)\le(3/2+3/4)/6=3/8$. Theorem 239.1 therefore proves both exact values for arbitrary original walks and all starts, rather than only comparing candidate periods.

Attainment keeps the even route between the two translations: the seven-edge word $PJJPJJJ$ follows $T,E,T,B$. From phase $-3$ its two $P$ steps pass through zero to $3$, the two intervening $J$ steps preserve phase, and the final three $J$ steps restore $-3$; its center gain is $11/4$. From the literal free Bob zero row at $u$, $j\ge1$ repetitions have terminal score $11j/4-3$. In the smaller graph $PJJJ$ follows $T,B$, has an eigenphase $-3/2$ and center gain $3/2$ in four edges. From actual zero its score after $j$ blocks is $3j/2-3/2$ for odd $j$ and $3j/2$ for even $j$; the reached phase closes over eight edges. Orientation lifts close over fourteen and eight edges respectively. The inherited bounded row comparisons and fixed legal Alice connectors transfer the rates to every prescribed start, charging their real durations. The difference is $11/28-3/8=1/56>0$, with no reward or time rescaling. $\square$

## 240. Attribution and retained boundary of the even-clock extension

This compact manuscript renders the Q6.1 research author's `q61/cross-hub-even-clocks.txt`, SHA-256 `76d3921be61f255b31a9406c78b2678d7aa69bb738cedb5fe5d531dec2d48867`. Its companion `q61/proof.txt` has SHA-256 `9095f27253d5855414691c91e8f8aa8a1a610ac62be1c512b8961b51843abe56`. The original paper attribution above is unchanged; the row calculus, sharp allowance, mirror construction, start comparisons and witness cutoff are inherited from §§219–225,229,235,237. The new inference is to retain hub-changing even excursions inside the minimum-cost clock graph and prove effective eventual periodicity for these costs, instead of deleting such motion. Literature status is `repo-derived`, without a fresh literature search or external priority claim. The accepted multi-hub antecedent §§237–238 is Theory #1305, revision `2477ec84ed258fdf46ad2bf2e4e546bf2c6f9c6d`; its accepted bytes are preserved. Antecedent source was read checkout-free at Theory `3472de2ad6214a9a769b006ce3b4c710349bfa9a`; the Continuation V manuscript there has SHA-256 `a1c1d8c1a6a8ad018c9c090823116fe0b4859a074f02c386a7cda1329075ffc0`.

Independent ordinary-mathematical audit `q61-even-audit/audit.txt`, SHA-256 `34c5fce777728500811c2f5e0bbc8bdb44e3941a2ccf4357f03a23b675b2e1d8`, approves this source, algorithm and fixture. Its independently authored exact replay reports PASS; this publication preparation did not rerun it. The audit explicitly checks the finite prefix of the full $C_k$ table and the actual-row optimizer above. Finite replay supports those fixtures; the universal length and arithmetic assertions rest on the proof. The separate separator source `q61/even-clock-value-separation.txt`, SHA-256 `391928f67d81eb957762ee51256b12bacb56dbdea545f0a7b358482a160a8d6a`, is independently APPROVED by `q61-even-separator-audit/audit.txt`, SHA-256 `019d49202c36db95cb7d2c58f4507afcd5e97fe226053206daa5300deeb51203`. That audit checks the literal original matrices, primitive 13/12-vertex graphs, every clock residue, exact row periods and uniform all-horizon bounds; its independent exact replay reports PASS. Both independent approvals and inclusion of the separator were separately confirmed by the coordinator.

The supplied decomposition, interchangeable labels, wide irrational matrices, minimum-clock cycle condition at every admitted length, true reflection durations and original offline quantifier order remain essential hypotheses. No unrestricted Q6.1/Q6.2 solution or periodic attainment of the baseline is asserted. The proof includes cutoff equality and every closed threshold, rather than only strict comparisons. This is ordinary analytical publication, not Lean/kernel verification or frozen coverage, and supplements [Requests #1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930).

## 追加锚（本行以下为增补区）
