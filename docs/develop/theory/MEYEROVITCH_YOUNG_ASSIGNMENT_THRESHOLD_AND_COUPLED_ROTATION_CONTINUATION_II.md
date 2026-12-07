# Meyerovitch–Young assignment threshold and coupled rotation, continued II

> This volume continues [Continuation I](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md) after §99. It gives mathematical proofs for two parameter regimes of the physical two-component game.

## 100. Physical conventions and a common reset-cycle cutoff

Use the literal matrices and horizon convention of [§99](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#99-sharp-physical-profile-threshold-for-two-constant-speed-components) and the loss relaxation of [§98](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#98-exact-finite-width-two-speed-relaxation-and-the-irrational-plateau). Thus $K=\mathbb Q(\sqrt2)$ has its positive real embedding, $0<p\le q$, $c_A,c_B,R>0$ belong to $K$, $L=2R$, and $C=c_A+c_B$. Alice has the two loops and two switches of §99, all of duration one; her initial vertex is prescribed and her terminal vertex is free. Bob's original complete two-state graph has both loops and **two free Bob endpoints**: his entire path is minimized offline, starting its min-plus row at $(0,0)$ and taking the minimum of its two final entries.

Write $y=x+R\in[0,L]$, initially $L/2$. The physical loop updates are $y\mapsto\min(L,y+p)$ at $A$ and $y\mapsto\max(0,y-q)$ at $B$; switches preserve $y$. If $Z_A,Z_B$ are actual total overshoots, the additive mean loss and literal payoff are

$$
D(w)=c_As_{AB}+c_Bs_{BA}+\frac{Z_A+Z_B}{2},\qquad
F(w)=-D(w)-\frac{|y_{\rm end}-L/2|}{2}.
\tag{100.1}
$$

The correction is at most $L/4$. The original objective takes $n\to\infty$ at this fixed width, maximizing $F(w)$ over legal words of exactly $n$ edges. A turn, an endpoint contact or a reset supplies no additional stopping option. A reset below means a **strict physical clip**: its output profile is $u=(A,L)$ or $v=(B,0)$. Landing exactly at an endpoint is uncut. A reset fixes the projective difference, retaining the accumulated mean score; it does not restart Bob's minimization. Enumeration uses these actual width-$L$ transitions and both actual switches, with no instantaneous transport or substituted guard width.

**Lemma 100.1 (One-sided uncut estimate implies a finite reset cutoff).** Suppose $\rho>0$ and $K_0\ge0$ in $K$ satisfy

$$
D(w)\ge\rho |w|-K_0
\tag{100.2}
$$

for every uncut segment from every physical profile. Given a legal closed physical word containing a strict clip, with witnessed loss rate $\mu<\rho$, put

$$
\kappa=K_0+\rho,\qquad
N=\left\lfloor\frac{2\kappa}{\rho-\mu}\right\rfloor.
\tag{100.3}
$$

Enumerate all positive-length legal physical words of length at most $N$ from $u$ and $v$ that return to their own starting profile, and minimize $D(w)/|w|$. This finite minimum $\lambda$ exists, belongs to $K$, is at most $\mu$, and is the global optimal loss rate. In particular $V_R=-\lambda$, and an eventually periodic original Alice word attains it from either prescribed start.

**Proof.** A first-reset arrow starts at $u$ or $v$, has no strict clip before its last edge, and ends with that clip. Applying (100.2) before the last edge, whose loss is nonnegative, gives

$$
D(\text{arrow})\ge\rho\ell-\kappa.
\tag{100.4}
$$

These arrows form a possibly infinite directed multigraph on exactly two reset profiles. A simple directed cycle has at most two arrows. If its duration is $T$ and rate at most $\mu$, summing (100.4) gives $(\rho-\mu)T\le2\kappa$, hence $T\le N$.

Rotate the witnessed word at a strict-clip output. It is a closed reset walk, so a simple cycle in its decomposition has rate at most $\mu$ and is included in the enumeration. Every simple reset cycle of rate at most $\mu$ is included; every other one has rate greater than $\mu\ge\lambda$. Thus every reset cycle has loss at least $\lambda$ times its duration. Closed uncut words also have rate at least $\rho$, by applying (100.2) to arbitrary repetitions.

For any word, separate the prefix through its first reset, its intervening reset walk, and its final uncut tail. Delete simple cycles from the reset walk. Its remaining path has at most one arrow, to which (100.4) applies; no bound on that arrow's duration is needed. The prefix satisfies the same estimate from its arbitrary initial profile, and the tail satisfies (100.2). Since $\lambda\le\mu<\rho$, all three remaining pieces cost at least $\lambda$ times their durations minus a uniform constant. If there is no reset, use (100.2) directly. Hence $D(w)\ge\lambda|w|-O(1)$ for every word.

Each enumerated reset profile is accessible by finitely many switches and saturating loops from either prescribed start. Repeat a minimizing word after such a prefix. Its unfinished period and (100.1) have bounded error at every horizon. This gives the matching value and attainment. Finite enumeration, exact comparison and division by positive integer lengths return an element of $K$. $\square$

## 101. Exact terminating algorithm throughout the residual range $r\ge p$

Put, with exact floor and endpoint equality,

$$
\begin{gathered}
M=\lfloor L/q\rfloor,\quad r=L-Mq\in[0,q),\quad
D_0=2+M(1+q/p),\quad G=1+r/p,\\
\beta=(q-r)/2,\quad \lambda_0=C/D_0,\quad
C_*=D_0\beta/G,\quad H=M(1+q/p)+L/p.
\end{gathered}
\tag{101.1}
$$

**Theorem 101.1 (All residuals $r\ge p$).** For every parameter choice above with $r\ge p$, a terminating exact algorithm computes $V_R\in K$ and decides eventual periodic attainment. Rational $p/q$, and $M=0$, use the finite physical-profile algorithm of Theorem 99.1. For irrational $p/q$ and $M\ge1$ the remaining algorithm is:

1. If $\lambda_0\le p/2$ and $C\le C_*$, return $V_R=-\lambda_0$. An eventually periodic optimizer exists when $\lambda_0=p/2$; when $\lambda_0<p/2$, its existence is exactly the criterion of Theorem 102.1.
2. Otherwise obtain a strict reset witness $\mu<\lambda_0$ as below and apply Lemma 100.1 with $\rho=\lambda_0$ and

$$
K_0=\lambda_0H+\frac{|c_A-c_B|}{2}.
\tag{101.2}
$$

In the second case the returned loss rate is strictly below $\lambda_0$ and an eventually periodic optimizer exists. All comparisons with an arbitrary threshold in $K$, including equality, are thereby decidable.

**Proof.** The finite cases are exactly within §99: rational shifts have finite reachability at every width, and $M=0$ gives $L<q<p+q$. For the other cases, the three-candidate lower bound on loss in Theorem 98.1 and the uncut attainment in Theorem 98.2 agree precisely when $\lambda_0\le p/2$ and $C\le C_*$. If $\lambda_0=p/2$, repeated $A$ loops attain the value.

For (101.2), let $a,b,s$ count the two loop types and switches in any uncut segment. Each $B$ run has at most $M$ loops, and there are at most $s/2+1$ such runs, including partial end runs. Thus $b\le M(s/2+1)$. Uncut displacement gives $pa-qb=y_{m end}-y_{m start}\le L$, so

$$
|w|\le D_0s/2+H,\qquad
D(w)\ge Cs/2-|c_A-c_B|/2.
\tag{101.3}
$$

These imply (100.2) with the stated constants, uniformly over initial profiles and empty loop runs.

If $\lambda_0>p/2$, the single $A$ loop at $u$ is a strict-reset witness of rate $\mu=p/2$. Otherwise the second case has $C>C_*$. Start at $(A,0)$, make a maximal uncut $A$ ascent, switch, take $M$ uncut $B$ loops, and switch back. At every high turn $y=L-\delta$ with $0\le\delta<p$; since $r\ge p$, all these $M$ negative loops are uncut, including endpoint contacts. After $k$ such short negative stages and the next ascent, the deficit is

$$
\delta_k=(L+kMq)\bmod p\in[0,p).
\tag{101.4}
$$

Now take $M+1$ negative loops and switch back to $A$. The final negative loop strictly clips by $q-r+\delta_k$, closing the physical word at $(A,0)$. For $t=k+1$ its loop counts, physical duration and loss are

$$
\begin{aligned}
b&=tM+1,& a&=(tMq+r-\delta_k)/p\in\mathbb Z_{\ge0},\\
n_t&=tD_0+G-\delta_k/p,& w_t&=tC+\beta+\delta_k/2,\\
w_t-\lambda_0n_t
&=\beta-\lambda_0G+(1/2+\lambda_0/p)\delta_k.
\end{aligned}
\tag{101.5}
$$

Here $Mq/p$ is irrational. The elementary irrational-rotation density theorem makes the forward deficits dense modulo $p$; it follows, for example, from pigeonhole approximation by arbitrarily small nonzero circle steps. Since $C>C_*$ makes $\beta-\lambda_0G<0$, sequential exact testing of $k=0,1,\ldots$ finds $w_t/n_t<\lambda_0$ in finite time. Rotate this actual word at its reset output to obtain the witness for Lemma 100.1. This proves termination and exact value computation; no quantitative or polynomial bound on the witness search is asserted. The periodic decision in the first case is proved next. $\square$

## 102. Exact periodic equality and its arithmetic decision

**Theorem 102.1 (Strict plateau and resonance boundary).** Suppose $r\ge p$, $M\ge1$, $p/q\notin\mathbb Q$, and $\lambda_0<p/2$.
If $C<C_*$, no eventually periodic original Alice word attains $V_R=-\lambda_0$.
If $C=C_*$, an eventually periodic optimizer exists if and only if

$$
\exists k\in\mathbb Z_{\ge0}:\qquad L+kMq\in p\mathbb Z.
\tag{102.1}
$$

This congruence has at most one candidate $k$ and is decidable by rational arithmetic in the basis $1,\sqrt2$.

**Proof.** First reduce a periodic control to a closed physical profile. Compositions of the clipped translations in §99 have the form $y\mapsto\operatorname{clip}_{[a,b]}(y+D)$, allowing a constant map. If $D>0$ or $D<0$, its iterates reach the respective fixed upper or lower endpoint after finitely many periods; if $D=0$, it is idempotent. Thus every eventually periodic control has an eventually periodic physical profile, without assuming its first period is closed.

Switchless controls must be treated separately: the two rates are $p/2$ and $q/2$, both strictly above $\lambda_0$. A switch-only period has rate $C/2>\lambda_0$, since $D_0>2$. For every remaining closed period containing switches, rotate cyclically to $A$ and parse $k_0\ge1$ complete rounds, allowing zero loop counts. There are exactly $k_0$ negative runs. If their lengths are $b_i$, define

$$
J=\#\{i:b_i\ge M+1\},\quad
T=\sum_i\max(b_i-M-1,0),\quad
d=\sum_i\max(M-b_i,0).
$$

Then $J\le k_0$, $b=Mk_0+J+T-d$, and
$Z_B=(q-r)J+qT+E$ with $E\ge0$. Summing (98.4) on this closed profile gives

$$
\begin{aligned}
D(w)-\lambda_0|w|
={}&(\beta-\lambda_0G)J+(q/2-\lambda_0)T
+(1/2-\lambda_0/p)Z_A\\
&+(1/2+\lambda_0/p)E+\lambda_0(1+q/p)d.
\end{aligned}
\tag{102.2}
$$

This identity and $J\le k_0$ are used only for switched closed periods, not for a $B$-only word. When $C<C_*$ every displayed coefficient is positive. Equality forces $J=T=Z_A=E=d=0$, so each negative run has $M$ loops and the closed displacement is $pa-qMk_0=0$, impossible by irrationality.

When $C=C_*$ only the coefficient of $J$ vanishes. Equality forces $T=Z_A=E=d=0$. Each negative run therefore has $M$ or $M+1$ loops; a long run starts exactly at $L$, clips exactly $q-r$, and ends at $0$. If there is no long run, the same irrational displacement obstruction applies. Between two successive long runs let there be $k$ short negative runs. The intervening uncut motion from $0$ to $L$ satisfies $pa-kMq=L$, proving (102.1). Conversely (102.1) gives $\delta_k=0$ in (101.5), whose actual closed reset period has rate $\lambda_0$.

Finally write $L/p=a+b\sqrt2$ and $Mq/p=c+d\sqrt2$ with rational coefficients. Irrationality gives $d\ne0$. The only candidate is $k=-b/d$; test that it is a nonnegative integer and that $a+kc$ is an integer. This includes nonintegral $L/p$ resonance and completes the exact decision. $\square$

When $N_A=L/p$ is an integer, the literal period $a^{N_A}s_{AB}b^{M+1}s_{BA}$ realizes $(C+\beta)/(D_0+G)$. Together with §§98 and 101 this gives $V_R=-\min\{\lambda_0,(C+\beta)/(D_0+G),p/2\}$ for $r\ge p$, with every tie included. The congruence above explains why integral sweep width is sufficient but unnecessary for periodic boundary attainment.

## 103. The separate zero-remainder theorem

**Theorem 103.1 (Zero remainder, $M\ge2$).** In the same physical game suppose $p/q$ is irrational and $L=Mq$ for an integer $M\ge2$. Put

$$
m=M-1,\qquad D_*=2+m(1+q/p),\qquad \rho_*=C/D_*.
$$

Then a terminating exact algorithm computes $V_R\in K$. An eventually periodic original Alice word attains it from either prescribed start, and its optimal loss rate satisfies $-V_R<\rho_*$. This is a separate $r=0$ result; it does not extend Theorem 101.1 by substituting $r<p$ into its uncut baseline.

**Proof.** An uncut $B$ run has at most $M$ loops. A run of $M$ starts at $L$ and ends at $0$. There can be at most one such run in an uncut segment: after it, a second would require uncut transport from $0$ to $L=Mq$, hence $ap-bq=Mq$ for nonnegative integers $a,b$. Irrationality would force $a=0$ and $b=-M$, impossible. This argument includes partial end runs and intervening switch-only stretches.

If $s$ counts switches and $b$ negative loops, it follows that $b\le m(s/2+1)+1$. Using the uncut displacement bound as in (101.3), set

$$
H_*=(m+1)(1+q/p)+L/p,\qquad
K_{0,*}=\rho_*H_*+|c_A-c_B|/2.
$$

Then every uncut segment satisfies $|w|\le D_*s/2+H_*$ and $D(w)\ge\rho_*|w|-K_{0,*}$, uniformly over its initial profile.

For a strict witness start at $(A,0)$. Repeated maximal uncut positive ascents separated by $m$ negative loops and both switches are legal: their high deficits are below $p\le q=L-mq$. After $k$ short negative stages and the next ascent the deficit is

$$
\delta_k=(L+kmq)\bmod p\in(0,p).
$$

It is never zero, since $(M+km)q/p$ is irrational, and its forward orbit is dense because $m\ge1$. At this high turn take $M=m+1$ negative loops and switch back. The last loop strictly clips by $\delta_k$ and closes at $(A,0)$. With $t=k+1$ the physical counts and costs are

$$
\begin{aligned}
b&=tm+1,& a&=((tm+1)q-\delta_k)/p\in\mathbb Z_{\ge0},\\
n_t&=tD_*+(1+q/p)-\delta_k/p,& w_t&=tC+\delta_k/2,\\
w_t-\rho_*n_t&=-\rho_*(1+q/p)+(1/2+\rho_*/p)\delta_k.
\end{aligned}
\tag{103.1}
$$

The last expression is negative for a sufficiently small positive deficit. Exact sequential testing therefore finds a witness $\mu<\rho_*$. Rotate it at the negative reset and apply Lemma 100.1 with $\rho=\rho_*$, $K_0=K_{0,*}$. This proves every assertion, with cutoff $\lfloor2(K_{0,*}+\rho_*)/(\rho_*-\mu)\rfloor$. $\square$

## 104. Phase-count bound for the finite enumeration

**Proposition 104.1 (Enumeration cost conditional on the cutoff).** In either application of Lemma 100.1, let $N\ge1$ be its cutoff and put $J_N=\min\{N+1,\lfloor L/p\rfloor+1\}$. At any layer up to $N$, the number of phase/vertex states from the two reset starts together is at most $4(N+1)J_N$. The minimum closed-word rate is computable in

$$
O\bigl(N^2J_N\log(N+2)\bigr)
\tag{104.1}
$$

exact field arithmetic and comparison operations. These operations have polynomial bit length in the input encoding and $\log(N+2)$, conditional on the supplied cutoff and witness; this gives no polynomial bound on $N$ or on the witness search.

**Proof.** Since the last strict clip, or since the reset start if none occurred, each phase is

$$
y=y_0+ap-bq\in[0,L],\qquad y_0\in\{0,L\},\quad 0\le a,b\le N.
$$

Fix $y_0,b$. The permitted integers $a$ lie in an interval of length $L/p$ and in $[0,N]$, giving at most $J_N$ choices. Two seeds and two Alice vertices give the stated bound; multiple representations only reduce it. The number of loops is bounded by the layer, while arbitrarily many switches at a fixed phase give only the two Alice vertices.

For each reset start separately, run dynamic programming over (length, Alice vertex, exact phase), retaining the least accumulated $D$ and a predecessor for each entry. Each state has two outgoing physical edges. At positive layers record entries returning to that same starting profile and minimize their loss divided by the layer. Future legality and incremental loss depend only on the current profile, so discarding larger losses is sound. There are $N$ layers; a balanced dictionary gives (104.1). Predecessors recover an actual minimizing word.

Phases and clipping losses are sums of fixed input field elements with integer coefficients polynomially bounded in $N$; summing at most $N$ losses preserves that property. A common rational denominator for the fixed input bounds their bit lengths polynomially in its encoding and $\log(N+2)$; division by a layer has the same bound. To determine the sign of $a+b\sqrt2$, handle zero coefficients and equal signs directly; for opposite signs compare $a^2$ with $2b^2$ and retain the sign of the larger summand. Equality to zero requires $a=b=0$. Integer floors follow by exact bracketing and binary search. Thus equality, order, endpoint clipping tests, floors and all rate comparisons are exact in $K$. $\square$

## 105. Source and remaining parameter range

Meyerovitch and Young pose the original offline problem in §4 equation (6) and Question 6.1 of *Rationality and computability of the covering radius for sofic shifts*. [arXiv:2603.21449v1](https://arxiv.org/abs/2603.21449v1)

For $r=0$ and $M=1$, the width is $L=q<p+q$ and §99 provides an exact finite solver. The remaining two-component range for the exact solver is irrational $p/q$ with $L\ge p+q$ and $0<r<p$ outside the previously computed sectors. General Q6.1 allows arbitrary primitive graph pairs.

## 追加锚（本行以下为增补区）

## 106. Low remainders: greedy dominance and a finite countdown image

Retain exactly the physical game, prescribed Alice start, offline free Bob endpoints, loss $D$, and strict-reset convention of §100. Every switch has duration one, endpoint contact is uncut, and (100.1) supplies the bounded terminal correction. Write

$$
L=Mq+r,\qquad M\ge2,\qquad 0<r<p\le q,\qquad
p/q\notin\mathbb Q,\qquad m=M-1.
\tag{106.1}
$$

All physical parameters belong to $K=\mathbb Q(\sqrt2)$ in its positive real embedding. The construction below allows more than one persistent countdown state; it requires no synchronization or mixing hypothesis.

**Lemma 106.1 (Greedy dominance and the countdown).** Fix any initial phase $y\in[0,L]$ at $A$. Alternating maximal uncut $A$ and $B$ runs maximizes the cumulative number of $B$ loops after any specified number of complete rounds, among all uncut words with that many rounds. Empty runs are allowed. If $b_i$ is its cumulative $B$ count, with $b_0=0$, then

$$
\begin{gathered}
\mathcal A(b)=\left\lfloor\frac{L-y+bq}{p}\right\rfloor,
\qquad \mathcal B(a)=\left\lfloor\frac{y+pa}{q}\right\rfloor,\\
a_i=\mathcal A(b_{i-1}),\quad b_i=\mathcal B(a_i),\qquad
d_b=(L-y+bq)\bmod p,\\
b_{i+1}=b_i+m+c(d_{b_i}),\qquad
c(\theta)=\begin{cases}1&0\le\theta\le r,\\0&r<\theta<p.\end{cases}
\end{gathered}
\tag{106.2}
$$

The visited integer positions $b_i$ are exactly the zero states of the countdown driven by the rotation $\theta\mapsto\theta+q\bmod p$ on $E=\{0,\ldots,m\}$:

$$
G_c(0)=m-1+c,\qquad G_c(j)=j-1\quad(j>0).
\tag{106.3}
$$

Proof. If $a,b$ are cumulative uncut loop counts, the phase is $y+pa-qb$. The upper guard bounds the next cumulative $A$ count by $\mathcal A(b)$, and the lower guard bounds the next cumulative $B$ count by $\mathcal B(a)$. Both functions are nondecreasing. Induction on the rounds bounds both counts of any competitor by the greedy counts: from $\widehat b_{i-1}\le b_{i-1}$ obtain $\widehat a_i\le\mathcal A(\widehat b_{i-1})\le a_i$ and then $\widehat b_i\le\mathcal B(\widehat a_i)\le b_i$. Truncating the final $B$ run preserves this bound.

After a maximal ascent the phase is $L-d_b$. Since $0\le d_b<p\le q$, the following maximal descent has $M$ loops if $d_b\le r$ and $M-1$ otherwise. This proves (106.2), including its weak endpoint inequality. A visit followed by a jump of $m+c$ positions is represented by (106.3), with initial countdown zero; between visits it counts down. A word beginning at $B$ has an initial partial $B$ run of at most $M$ loops. Remove that run and, if present, its following switch before applying dominance at the new $A$ phase. A final partial $A$ run is covered by the displacement identity and needs no change to the round comparison. $\square$

**Lemma 106.2 (Effective regular-window rank and invariant image).** A finite coding word is regular if some realizing phase has all its samples outside $\{0,r\}$. There is an effective integer $H\ge1$ and an effective $d\ge1$ such that every regular word of length at least $H$ has rank $d$, where rank is the cardinality of the image of $E$ under its successive countdown maps. At phases whose preceding $H$ samples are regular, the image

$$
S(\theta)=G_{c(\theta-q)}\circ\cdots\circ
G_{c(\theta-Hq)}(E)
\tag{106.4}
$$

has $d$ elements. If the current sample is also regular, $G_{c(\theta)}$ maps $S(\theta)$ bijectively onto $S(\theta+q)$.

Proof. For length $h$, sort and deduplicate the exact circle endpoints

$$
\{-kq,\ r-kq\pmod p:0\le k<h\},
\tag{106.5}
$$

using $0,p$ to cut the circle. Evaluate the coding at one midpoint of every nonempty open cell. These give precisely all regular words: a regular phase has an open neighborhood with the same word, and that word is constant on its partition cell. Endpoints and midpoints lie in $K$. Compute each rank by applying the maps to the finite set $E$.

Let $d_*$ be the minimum rank over all nonempty regular words. It exists because ranks are integers between $1$ and $m+1$. Choose a word $w_*$ attaining it; it is realized throughout a nonempty open interval $I$. Irrational rotation visits $I$ from every phase. The open sets $I-kq$, $k\ge0$, cover the compact circle, so finitely many suffice. There is therefore a uniform finite bound on the time to hit $I$. Any sufficiently long regular word contains the whole word $w_*$ after such a hit. Composing maps before or after that subword cannot increase its rank, so every sufficiently long regular word has rank exactly $d_*$.

The following stopping test needs neither $w_*$ nor that bound. Enumerate $h=1,2,\ldots$ using (106.5), until all regular words of lengths $h$ and $h+1$ have one common rank $d$. Set $H=h$. The preceding argument proves termination. For soundness of the first passing test, the image of a regular $(H+1)$-word is contained in the image of its last $H$ maps; both have $d$ elements, hence these images coincide. Applying this equality successively proves that the image of every longer regular word equals the image of its final $H$ maps. No shorter regular word can have smaller rank: its open realization interval permits a regular extension to length at least $H$, which would then also have smaller rank. Thus $d=d_*$.

Apply the suffix-image equality to the $H+1$ samples from $\theta-Hq$ through $\theta$. It gives $G_{c(\theta)}S(\theta)=S(\theta+q)$. Both sets have cardinality $d$, so this is a bijection. No assertion that $d=1$ is needed. $\square$

Define $U(\theta)=\mathbf1_{\{0\in S(\theta)\}}$ wherever the preceding $H$ samples are regular, and define $U(\theta)=0$ at all other phases. This is an exactly computable $0$–$1$ step function. Its possible exceptional points are

$$
\mathcal E_H=\{e+jq\pmod p:e\in\{0,r\},\ 1\le j\le H\}.
\tag{106.6}
$$

Compute its open-cell values by (106.4); its values at these finitely many points have just been specified. In particular

$$
\alpha=\frac1p\int_0^pU(\theta)\,d\theta\in K.
\tag{106.7}
$$

**Lemma 106.3 (Cyclic fairness and all endpoint landings).** For any initial phase, any initial countdown state in $E$, and any $N\ge0$, let $T_N$ count its zero states at positions $0,\ldots,N-1$. Then

$$
\left|T_N-\frac1d\sum_{k=0}^{N-1}U(\theta+kq)\right|
\le3H+5.
\tag{106.8}
$$

Proof. First take a segment for which the preceding $H$ samples and all current samples are regular. Start one path from each of the $d$ elements of its initial $S$. Bijectivity keeps their states distinct and makes them exhaust every subsequent $S$. Their total number of visits at each position is therefore $U$.

Order the paths by their countdown states. If none is at zero, subtracting one preserves the order. If a path visits, it is first. Its new state is $m$ when $c=1$, or $m-1$ when $c=0$; all other new states are at most $m-1$. The only possible tie is $c=0$ with another old state $m$, which would be a collision, excluded by bijectivity. The visiting path moves to the end and the others retain their order. Visits consequently follow a fixed cyclic order of the $d$ paths. Each path's total differs from the aggregate divided by $d$ by at most one over the whole segment.

An irrational rotation hits each of $0,r$ at most once: two hits of the same point would give a nonzero integer multiple of $q$ in $p\mathbb Z$. Thus there are at most two exceptional current positions. Remove them and split into at most three regular segments. Remove the first $H$ positions of each segment, or the whole segment if shorter. On each surviving segment the actual countdown lies in the image of its preceding $H$ maps, so the cyclic estimate applies to that path. There are at most $3H+2$ removed positions and at most three surviving segments. Each removed position contributes at most one to the difference, since its visit indicator and $U/d$ both lie in $[0,1]$. This proves (106.8).

At exceptional current positions the actual map still uses $c(0)=c(r)=1$; only their contributions to the estimate were set aside. Points in (106.6) following them are covered by the discarded initial $H$ samples. No guard contact has been reclassified as a strict clip. $\square$

## 107. Effective uncut rate, field membership and every closed comparator

**Theorem 107.1 (Effective frequency and exact uncut rate).** With $H,d,U,\alpha$ as above, put $a_0=\alpha/d$. Then

$$
a_0\in K,\qquad \frac1{m+1}\le a_0\le\frac1m,
\qquad
\rho_U=\frac{C}{2+(1+q/p)/a_0}\in K.
\tag{107.1}
$$

For each exact $\varepsilon\in K$ with $0<\varepsilon<a_0$, one can compute $B_\varepsilon$ such that every countdown satisfies

$$
|T_N-a_0N|\le\varepsilon N+B_\varepsilon.
\tag{107.2}
$$

One can also compute $K_\varepsilon\ge0$ such that every uncut physical segment, from every initial physical profile, satisfies

$$
D(w)\ge\rho_\varepsilon|w|-K_\varepsilon,
\qquad
\rho_\varepsilon=
\frac{C}{2+(1+q/p)/(a_0-\varepsilon)}.
\tag{107.3}
$$

The infimal uncut asymptotic loss is exactly $\rho_U$, attained at every horizon in the limit by the physical greedy word.

Proof. Here is an explicit effective rotation estimate, including point values. Represent $U$ on the circle as the sum of $J$ disjoint half-open intervals on which its open-cell value is one, plus corrections supported on $e$ partition points. Each correction has absolute size at most one. Both $J,e$ are computed from its finite exact partition. Set $W=8J+e$. For a convergent $A/Q$ to the irrational $\eta=(q/p)\bmod1$, the $Q$ orbit points of any starting phase are at circle distance less than $1/Q$ from the corresponding points with step $A/Q$, because $|\eta-A/Q|<1/Q^2$. The latter are a translated $Q$-point grid. Its count in any half-open interval differs from $Q$ times that interval's normalized length by at most two. Perturbation by less than $1/Q$ changes membership only at grid points within $1/Q$ of either endpoint; there are at most three per endpoint. The interval discrepancy is therefore at most eight. Each exact partition point occurs at most once in a $Q$-block of the irrational orbit, adding at most $e$. Consequently every such block satisfies

$$
\left|\sum_{k=0}^{Q-1}U(\theta+kq)-\alpha Q\right|\le W.
\tag{107.4}
$$

This also covers singleton changes at endpoints. Continued fractions and their floors are exact in $K$, and their denominators are unbounded. Choose $Q$ with $W/Q\le\varepsilon$. Splitting a length $N$ into full $Q$-blocks and one remainder gives

$$
\left|\sum_{k=0}^{N-1}U(\theta+kq)-\alpha N\right|
\le\varepsilon N+Q.
\tag{107.5}
$$

Divide by $d\ge1$ and combine with (106.8). Thus $B_\varepsilon=Q+3H+5$ suffices in (107.2), uniformly in phase and countdown state. Successive visits have spacings $m$ or $m+1$, apart from a bounded initial wait. Their limiting frequency $a_0$ therefore lies in the interval in (107.1), and is positive.

For the greedy trajectory exactly $i$ visits occur in $[0,b_i)$. Hence

$$
\frac{b_i}{i}\longrightarrow\frac1{a_0},\qquad
b_i\le\frac{i+B_\varepsilon}{a_0-\varepsilon},
\tag{107.6}
$$

uniformly in its seed. For an arbitrary uncut word with $a,b$ loops and $s$ switches, Lemma 106.1 applies to at most $s/2+1$ rounds, allowing at most $M$ initial $B$ loops. Also $pa-qb=y_{\rm end}-y_{\rm start}\le L$. With $h=1+q/p$ this gives

$$
\begin{gathered}
b\le\frac{s}{2(a_0-\varepsilon)}+
\frac{1+B_\varepsilon}{a_0-\varepsilon}+M,\qquad
a\le(q/p)b+L/p,\\
|w|\le D_\varepsilon s/2+H_\varepsilon,\\
D_\varepsilon=2+\frac{h}{a_0-\varepsilon},\qquad
H_\varepsilon=h\left(\frac{1+B_\varepsilon}{a_0-\varepsilon}+M\right)+L/p.
\end{gathered}
\tag{107.7}
$$

The switch counts differ by at most one, so their loss is at least $Cs/2-|c_A-c_B|/2$. Uncut words lose only on switches. Thus (107.3) holds with

$$
K_\varepsilon=\rho_\varepsilon H_\varepsilon+|c_A-c_B|/2.
\tag{107.8}
$$

These constants cover switch-only words, empty loop runs, both initial vertices, and both partial end runs. As $\varepsilon\downarrow0$, $\rho_\varepsilon\uparrow\rho_U$, so no uncut infinite word has smaller limiting loss.

For the actual greedy word, bounded displacement gives $a_i=(q/p)b_i+O(1)$. Its first $i$ rounds have duration $2i+h b_i+O(1)$ and loss $iC$. Equation (107.6) gives rate $\rho_U$. Each round has at most $\lfloor L/p\rfloor+M+2$ edges; unfinished rounds have bounded duration and loss, so the same limit holds at every horizon. Start at the actual phase $L/2$ at $A$, or precede the construction by the actual switch to $A$ from $B$. Equation (100.1) gives literal payoff rate $-\rho_U$ with both Bob endpoints free. $\square$

**Theorem 107.2 (Field membership and closed comparison at every two-component width).** For the physical two-component family of §100, at every width $L>0$ in $K$ the horizon value exists, belongs to $K$, and the predicate $V_R\ge z$ is decidable for every $z\in K$, including equality. In (106.1), exact field-coordinate output and an eventually periodic optimizer are computable conditional on $V_R>-\rho_U$. That output search is not asserted to terminate when $V_R=-\rho_U$.

Proof. First consider (106.1). If no simple reset cycle has rate below $\rho_U$, fix any $\varepsilon$ from Theorem 107.1. Every simple reset cycle has rate at least $\rho_\varepsilon$. The cycle-deletion proof of Lemma 100.1, using its first-reset-arrow estimate and (107.3), gives $D(w)\ge\rho_\varepsilon|w|-O(1)$ for every word. The remaining reset walk has at most one arrow, and its prefix and uncut tail obey the same uniform estimates. Greedy attainment followed by $\varepsilon\downarrow0$ proves existence of the value and $V_R=-\rho_U$.

If some simple reset cycle has rate $\mu<\rho_U$, choose exact $0<\varepsilon<a_0$ with $\mu<\rho_\varepsilon$, by successively decreasing $\varepsilon$. Apply Lemma 100.1 with $\rho=\rho_\varepsilon$, $K_0=K_\varepsilon$. It gives existence of the value, its exact field coordinates, and a periodic optimizer after a finite access prefix. Thus these alternatives prove $V_R\in K$ without assuming an algorithm can first distinguish them.

For a threshold $z\le-\rho_U$, answer yes using the greedy word, including equality. Otherwise put $t=-z<\rho_U$, and compute $0<\varepsilon<a_0$ with $\rho_\varepsilon>t$. Enumerate all positive-length legal closed physical words from $u=(A,L)$ and $v=(B,0)$ up to

$$
N_z=\left\lfloor
\frac{2(K_\varepsilon+\rho_\varepsilon)}{\rho_\varepsilon-t}
\right\rfloor.
\tag{107.9}
$$

If $N_z<1$, the enumeration is empty. Answer yes precisely when a word in it has loss rate at most $t$, using a weak exact inequality in $K$. A passing word is directly repeatable from a reachable reset seed and proves the answer.

Conversely suppose $V_R\ge z$. If every simple reset cycle had rate at least $\rho_\varepsilon$, cycle deletion would force $V_R\le-\rho_\varepsilon<z$, a contradiction. A strict witness below $\rho_\varepsilon$ therefore exists, so Lemma 100.1 supplies a global minimum loss rate $\lambda=-V_R\le t$. Decompose an attaining closed reset word into simple reset cycles. Since none can improve the global minimum, one has rate exactly $\lambda$. It has at most two first-reset arrows, each of loss at least $\rho_\varepsilon\ell-(K_\varepsilon+\rho_\varepsilon)$. Its rate at most $t$ forces its duration to be at most (107.9). The enumeration finds it even when $\lambda=t$. This proves comparison at exact ties without a strict threshold-gap assumption.

For conditional coordinate output, enumerate $\varepsilon\downarrow0$ and legal closed reset words in a dovetailed search, until a word has rate below $\rho_\varepsilon$, then invoke Lemma 100.1. If $V_R>-\rho_U$, such a simple cycle exists by the first alternative above, so the search terminates. Under a supplied equality promise the coordinates are those of $-\rho_U$; the search itself supplies no finite equality-branch termination certificate. Deciding a single closed comparison at any given field threshold is not here identified with a terminating procedure that always outputs the unknown rational coefficients of $V_R$.

To cover all widths, rational $p/q$ and irrational widths $L<p+q$ use Theorem 99.1. For the other irrational widths write $M=\lfloor L/q\rfloor$, $r=L-Mq$. If $r\ge p$, apply Theorem 101.1. If $r=0$, $M\ge2$, apply Theorem 103.1. When $M=0$, or $M=1$ and $r<p$, the width is below $p+q$ and §99 applies. The only remaining case is (106.1). The critical equality $L=p+q$ has $M=1$, $r=p$ and belongs to Theorem 101.1. This proves the all-width assertion. $\square$

## 追加锚（本行以下为增补区）

## 108. Effective exact output for positive remainders near every multiple

**Proposition 108.1 (Finite separation and a strict reset witness).** In (106.1), let $N\ge M$ be an integer such that

$$
\operatorname{dist}(bq,p\mathbb Z)>r
\quad\hbox{for every integer }M\le b<N.
\tag{108.1}
$$

Put $h=1+q/p$ and

$$
\begin{gathered}
D_N=2+h\frac{(M-1)N}{N-1},\qquad
H_N=h\frac{MN}{N-1}+L/p,\\
\alpha_N=C/D_N,\qquad
K_{0,N}=\alpha_NH_N+|c_A-c_B|/2.
\end{gathered}
\tag{108.2}
$$

Every uncut segment satisfies $D(w)\ge\alpha_N|w|-K_{0,N}$. Given any closed physical word containing a strict clip and having rate $\mu<\alpha_N$, Lemma 100.1 computes the exact value and an eventually periodic optimizer by the cutoff

$$
\left\lfloor
\frac{2(K_{0,N}+\alpha_N)}{\alpha_N-\mu}
\right\rfloor.
\tag{108.3}
$$

Proof. Call a maximal nonempty $B$ run full when it has $M$ loops. Every uncut $B$ run has at most $M$ loops, and every full run starts in $[Mq,L]=[L-r,L]$. Between the starts of two consecutive full runs, the loop displacement is $ap-bq$ of absolute value at most $r$, and at least the first full run's $M$ negative loops have occurred. Condition (108.1) forces $b\ge N$ in each such gap. These gaps are disjoint, so for $J$ full runs and $b$ total negative loops, $J\le1+b/N$. There are at most $s/2+1$ nonempty $B$ runs when there are $s$ switches. Thus

$$
b\le(M-1)(s/2+1)+J
\le(M-1)s/2+M+b/N.
\tag{108.4}
$$

Together with $a\le(q/p)b+L/p$, this gives $|w|\le D_Ns/2+H_N$. The switch-cost estimate used in (107.8) proves the uncut bound. Each distance is exactly computable: with $a_b=\lfloor bq/p\rfloor$, compare $bq-a_bp$ and $(a_b+1)p-bq$. Finally apply the existing Lemma 100.1, with no bound imposed on an uncut flight or on total physical reachability. $\square$

**Theorem 108.2 (An effective neighborhood with unconditional exact coordinate output).** Fix $p,q,M,c_A,c_B$ as in (106.1), except that the width varies. One can compute $\epsilon\in K$, $0<\epsilon\le p$, such that at every

$$
L=Mq+r,\qquad r\in K\cap[0,\epsilon),
\tag{108.5}
$$

a terminating algorithm returns the exact field coordinates of $V_R$ and an eventually periodic attaining original Alice word from either prescribed start. This includes a nonempty interval of strictly positive remainders at every integer $M\ge2$, for every positive $C$.

Proof. Reuse the strict witness of Theorem 103.1 at $L_0=Mq$. Explicitly, put $m=M-1$, $D_*=2+mh$, $\rho_*=C/D_*$. From $(A,0)$ make maximal uncut positive ascents, use $m$ negative loops in each of $k$ intermediate rounds, and use $M$ in the last round, retaining both switches in every round. The final high deficit is

$$
\delta_k=(Mq+kmq)\bmod p\in(0,p).
$$

For $t=k+1$, (103.1) gives duration $n_t=tD_*+h-\delta_k/p$ and loss $w_t=tC+\delta_k/2$, with

$$
w_t-\rho_*n_t=-\rho_*h+(1/2+\rho_*/p)\delta_k.
\tag{108.6}
$$

Rotation by $mq$ modulo $p$ is irrational. Exact sequential testing of $k$ therefore finds $0<\delta_k<\rho_*h/(1/2+\rho_*/p)$, hence an explicit rate $\mu=w_t/n_t<\rho_*$. The sole strict clip is the last negative loop; the final switch closes at $(A,0)$. This is the same physical witness as in §103.

Choose $N>M$ so large that

$$
\alpha_N=\frac{C}{2+h(M-1)N/(N-1)}>\mu,
\qquad
\epsilon=\min\left(p,\min_{M\le b<N}
\operatorname{dist}(bq,p\mathbb Z)\right).
\tag{108.7}
$$

The first search terminates since $\alpha_N\uparrow\rho_*$. The finite minimum is positive by irrationality and is computed exactly in $K$. For every $0\le r<\epsilon$, (108.1) holds with the same $N$ and the same strict gap $\alpha_N>\mu$.

The witnessed word retains its old rate when the upper bound increases from $Mq$ to $Mq+r$. Run it from $(A,0)$. Before its final lower clip every old move was uncut, so all its old phases remain legal and unchanged under the larger upper bound. The final raw phase is still $-\delta_k$, so it still strictly resets to zero with the same loss. Its switches and duration are unchanged. Rotate at the lower reset output to base it at $(B,0)$. For $r>0$ apply Proposition 108.1 and Lemma 100.1; for $r=0$ use Theorem 103.1, or its uncut estimate in that lemma. These are terminating exact-output algorithms throughout (108.5). The interval is open at $\epsilon$: the strict separation certificate alone makes no assertion at that endpoint. $\square$

## 109. A seven-edge exact interval and its finite replay certificate

**Theorem 109.1 (Seven-edge interval fixture).** Set $p=1$, $q=\sqrt2$, $C=1$. For every positive split $c_A+c_B=1$, either prescribed Alice start, and every

$$
L\in K\cap[2\sqrt2,3]
\quad\left(\text{equivalently }R\in K\cap[\sqrt2,3/2]\right),
\tag{109.1}
$$

the exact value and an attaining period are

$$
V_R=\frac{2\sqrt2-5}{14},\qquad
s_{AB}\,b\,b\,s_{BA}\,a\,a\,a,
\tag{109.2}
$$

with the period entered at $(A,L)$ after a finite legal access prefix. The finite lower certificate below uses exact arithmetic and complete searches through proved cutoffs.

Proof. Write $\sigma=\sqrt2$, $r=L-2\sigma$ and $\mu=(5-2\sigma)/14$. The period takes phases

$$
L,\quad L,\quad L-\sigma,\quad r,\quad r,\quad
r+1,\quad r+2,\quad L.
\tag{109.3}
$$

The two negative loops and first two positive loops are uncut. The last loop strictly clips by $3-2\sigma>0$, including at $L=3$. Total loss is $1+(3-2\sigma)/2=5/2-\sigma$ in duration seven. At $r=0$, the second negative loop contacts zero without clipping.

For a matching lower certificate use the asymmetric split $c_A=1/3$, $c_B=2/3$. All constants below are exact. In the first row the zero-remainder estimate of §103 gives $D=3+\sigma$, $H=2(1+\sigma)+L$. The middle rows use (108.2), with separation minima

$$
\min_{2\le b<12}\operatorname{dist}(b\sigma,\mathbb Z)=5\sigma-7>1/100,
\qquad
\min_{2\le b<5}\operatorname{dist}(b\sigma,\mathbb Z)=3-2\sigma>17/100.
\tag{109.4}
$$

The closed upper endpoint needs its own contact argument. At $L=3$, $r=3-2\sigma$, a gap between successive full two-loop negative runs with $b=2$ is possible only with $a=3$. Its displacement is $r$, so its high endpoints must be exactly $2\sigma$ and $3$. Such a gap occurs at most once: two occurrences force an uncut return to $2\sigma$ after a positive number of negative loops, contradicting $a-b\sigma=0$. Gaps with $b=3$ or $4$ remain impossible, since their distances to $\mathbb Z$ are strictly larger than $r$. Every other gap has at least five negative loops. Thus $J\le2+b/5$, instead of $1+b/5$. The run count of (108.4) gives

$$
|w|\le D_5s/2+H_{\rm end},\qquad
D_5=(13+5\sigma)/4,\qquad
H_{\rm end}=15(1+\sigma)/4+3.
\tag{109.5}
$$

Equality remains uncut and the exceptional contact is retained. In each row set $\alpha=1/D$, $K_0=\alpha H+1/6$, and

$$
N_{\rm cut}=\left\lfloor
\frac{2\{\alpha(H+1)+1/6\}}{\alpha-\mu}
\right\rfloor.
\tag{109.6}
$$

The denominator is positive: $\mu<4/(13+5\sigma)$ reduces, after clearing positive denominators, to $45-\sigma<56$; the other two baselines are larger. Lemma 100.1 applies in every row using the seven-edge witness, with (109.5) in the last row.

| Width $L$ | Separation parameter | $D$ | $H$ | $N_{\rm cut}$ | Retained entries | Largest layer |
| --- | --- | --- | --- | --- | --- | --- |
| $2\sigma$ | zero remainder | $3+\sigma$ | $2+4\sigma$ | $59$ | $5107$ | $82$ |
| $2\sigma+1/100$ | $N=12$ | $(34+12\sigma)/11$ | $2411/1100+46\sigma/11$ | $70$ | $12619$ | $180$ |
| $2\sigma+17/100$ | $N=5$ | $(13+5\sigma)/4$ | $267/100+9\sigma/2$ | $98$ | $27370$ | $284$ |
| $3$ | $N=5$, one exceptional gap | $(13+5\sigma)/4$ | $27/4+15\sigma/4$ | $125$ | $24677$ | $194$ |

Here is a complete finite-state dynamic program for these certificates. Encode $a+b\sigma$ by reduced rational pairs $(a,b)$, coercing a rational $a$ to $(a,0)$. Identify states by exact equality of vertex and pair, and use exact comparisons. Addition is componentwise, multiplication is $(a,b)(c,d)=(ac+2bd,ad+bc)$, and division by $(c,d)\ne(0,0)$ is multiplication by $(c,-d)/(c^2-2d^2)$. For a sign, equal-sign coefficients are immediate; with opposite signs compare $a^2$ and $2b^2$ and retain the sign of the larger summand. Zero means both coefficients zero. To floor $x$, double a positive integer $B$ until $-B\le x<B$, then bisect the integer bracket until adjacent integers remain. These rules also compute the distances and floors in (109.4) and (109.6). Run the literal check below separately at each of the same four widths with $p=1$, $q=\sigma$, $c_A=1/3$, $c_B=2/3$.

```text
EDGES(A) = [a, s]                 # s denotes s_AB
EDGES(B) = [b, t]                 # t denotes s_BA

STEP((vertex,y), edge, p,q,L,c_A,c_B):
    if edge == s: return ((B,y), c_A)
    if edge == t: return ((A,y), c_B)
    raw = y + (p if edge == a else -q)
    y_new = min(L, max(0,raw))
    return ((vertex,y_new), abs(raw-y_new)/2)

CLOSED_SEARCH(L, D, H):
    p = 1; q = (0,1); c_A = 1/3; c_B = 2/3
    mu = (5-2*q)/14
    alpha = 1/D
    cutoff = floor(2*(alpha*(H+1)+1/6)/(alpha-mu))
    best = +infinity; certificate = NONE
    entries = 0; largest = 0
    for seed in [(A,L), (B,0)]:
        layer = { seed: (0, empty_word) }
        for n = 1,...,cutoff:
            next = empty ordered dictionary
            for state, (loss,word) in layer in insertion order:
                for edge in EDGES(state.vertex) in displayed order:
                    target,increment = STEP(state,edge,p,q,L,c_A,c_B)
                    candidate = loss+increment
                    if target absent in next or candidate < next[target].loss:
                        next[target] = (candidate, word concatenated with edge)
            layer = next
            entries = entries + size(layer)
            largest = max(largest,size(layer))
            if seed present in layer:
                rate = layer[seed].loss/n
                if rate < best:
                    best = rate
                    certificate = (seed,n,layer[seed].word,layer[seed].loss)
    return (cutoff,best,certificate,entries,largest)

for each of the four exact (L,D,H) rows in the table:
    run CLOSED_SEARCH(L,D,H)
    assert returned cutoff, entries, largest equal that row
    assert best == (5-2*(0,1))/14
    assert certificate == ((A,L),7,"sbbtaaa",5/2-(0,1))
```

Each layer is finite: at most $2^n$ legal words of length $n$ arise from one seed before merging; Proposition 104.1 gives a sharper bound. Retaining the least loss at a fixed state and length is exact because future guards, transitions and loss increments depend only on that state. Induction on length proves that each dictionary contains the minimum over every word at that state. Table entries sum all positive layer sizes for both seeds; largest layer is the maximum size of one seed's one layer. Equal-loss ties preserve the first word, and replacement preserves dictionary position. These conventions reproduce the displayed minimizing words. Lemma 100.1 makes these finite minima global all-word lower certificates.

For completeness, the independent comparison with Bob's literal offline minimum is reproduced below. On $a,b,s,t$ respectively put $(d_e,t_e)=(1,0),(-\sigma,0),(0,-1/3),(0,-2/3)$ and use

$$
Q_e=\begin{pmatrix}
t_e+d_e/2&t_e+d_e/2+L/2\\
t_e-d_e/2+L/2&t_e-d_e/2
\end{pmatrix}.
\tag{109.7}
$$

```text
for start in [A,B]:
    for n = 1,...,7:
        for every legal length-n word from start, using EDGES:
            row = (0,0); state = (start,L/2); loss = 0
            scores = [(0,0),(1,0)]       # both Bob starts, with zero score
            for edge in word:
                state,increment = STEP(state,edge,p,q,L,c_A,c_B)
                loss = loss+increment
                row = (min_i(row[i]+Q_edge[i,0]),
                       min_i(row[i]+Q_edge[i,1]))   # simultaneous update
                scores = [(j,z+Q_edge[i,j])
                          for (i,z) in scores for j in [0,1]]
            assert row[0]-row[1] == state.y-L/2
            assert (row[0]+row[1])/2 == -loss
            assert min(row) == -loss-abs(state.y-L/2)/2
            assert min(z for (j,z) in scores) == min(row)
```

There are exactly $2\sum_{n=1}^7 2^n=508$ tested Alice words per width; every index $i$ in the row minimum ranges over $\{0,1\}$. For any seed phase $y$, normalize its row to $((y-L/2)/2,-(y-L/2)/2)$, whose mean is zero and whose difference is that physical profile. The same row update checks (109.3) with $y=L$. It also verifies the auxiliary eleven-edge word $a\,a\,s\,b\,t\,a\,a\,s\,b\,b\,t$ from $(A,0)$, with rate $3\sigma/22$; the smaller seven-edge rate is used in (109.6). This normalization subtracts a common accumulated mean to check increments; it does not restart Bob's minimization at a reset.

To pass to the interval, each physical matrix entry is nondecreasing in $R$: only the off-diagonal entries increase. For a fixed Alice word every Bob path score, hence its offline minimum, is nondecreasing. Maximizing over words from the same prescribed Alice start preserves this order at each horizon. The two endpoint widths $2\sigma$ and $3$ have the same exact limiting value by the first and last complete searches. Intermediate horizon maxima are sandwiched between the endpoint maxima, so their limit is the same throughout the closed interval (109.1). The period (109.3) supplies attainment at every width there.

Changing the split with fixed $C$ changes $D(w)$ by a constant multiple of $s_{AB}-s_{BA}$, whose absolute value is at most one. Every word's score changes by a uniformly bounded amount, so the limiting value is unchanged. This extends the asymmetric certificates to every positive split of $C=1$. Both reset seeds are accessible as in Lemma 100.1. $\square$

## 追加锚（本行以下为增补区）

## 110. Capped greedy endpoints and the actual signed reset arrows

This append extends Theorem 107.2 from closed comparison to unconditional exact field-coordinate output in the remaining low-remainder range. Its baseline is Theory `dev` at revision `ebd340d9f56c69a474ce96154e6f679c31578762`, through §109. Retain the physical recurrence, prescribed Alice start, two free offline Bob endpoints, unit duration of every edge, and strict-reset convention of §100. Retain the countdown construction of §106 and its effective uncut estimates and rate from §107. In particular, assume for now

$$
L=Mq+r,\qquad M\ge2,\qquad 0<r<p\le q,\qquad
p/q\notin\mathbb Q,\qquad K=\mathbb Q(\sqrt2).
\tag{110.1}
$$

All parameters are exact elements of the positive real embedding of $K$. Let $u=(A,L)$ and $v=(B,0)$ be the actual strict-clip outputs. For a word $w$, write its signed defect at the uncut benchmark as

$$
\begin{gathered}
\Phi(w)=D(w)-\rho_U|w|,\qquad
h=1+q/p,\qquad a_0=\alpha/d,\\
\rho_U=\frac{C}{2+h/a_0},\qquad
\gamma=C-2\rho_U>0,\qquad \gamma a_0=\rho_Uh.
\end{gathered}
\tag{110.2}
$$

Here $H,d,U,\alpha$ are exactly those of Lemmas 106.2–106.3 and Theorem 107.1; no rank-one assumption is imposed. In normalized phase write $\omega=q/p$, $\ell=r/p$, $Tt=t+\omega\pmod1$, and $\widehat U(t)=U(pt)$. Thus $\int_0^1\widehat U=\alpha$.

**Lemma 110.1 (Capped-greedy endpoint lemma).** Temporarily start at $(A,y_0)$, where $y_0$ is either $L$ or $0$. Put

$$
\begin{gathered}
\mathcal A(b)=\left\lfloor\frac{L-y_0+bq}{p}\right\rfloor,
\qquad \mathcal B(a)=\left\lfloor\frac{y_0+pa}{q}\right\rfloor,\\
g_0=0,\qquad g_{i+1}=\mathcal B(\mathcal A(g_i)),\qquad
J(n)=\#\{i\ge0:g_i<n\}=\min\{i:g_i\ge n\}.
\end{gathered}
\tag{110.3}
$$

For any nonnegative integers $a,b$ with $y=y_0+ap-bq\in[0,L]$, the minimum number of switches in an uncut prefix having these loop counts and ending at $A$ is $2J(b)$. For an ending at $B$ it is $2J(b')+1$, where

$$
b'=\max\left(0,\left\lceil\frac{pa-L+y_0}{q}\right\rceil\right).
\tag{110.4}
$$

Both minima are attained by finite capped greedy runs, allowing empty runs, including zero loop counts and exact endpoint contacts.

Proof. The greedy cumulative counts obey Lemma 106.1. In the present range $g_{i+1}-g_i\in\{M-1,M\}$, so they are strictly increasing and unbounded. An uncut prefix ending at $A$ with $2i$ switches has completed $i$ negative stages; dominance forces $b\le g_i$. One ending at $B$ with $2i+1$ switches has reached at most $\mathcal A(g_i)$ positive loops. The condition $a\le\mathcal A(g_i)$ is equivalent to $b'\le g_i$. These prove necessity.

For sufficiency, alternate greedy runs, capping the cumulative positive count at $a$ and the cumulative negative count at $b$. Before either cap is reached, this is the uncapped greedy construction. If the positive cap is reached first, then $\mathcal B(a)\ge b$, by $y\ge0$, so the following negative run can finish at its cap. If the negative cap is reached first, then $\mathcal A(b)\ge a$, by $y\le L$, so the following positive run can finish at its cap. Each capped run stays within the physical interval: it only truncates a legal monotone run.

More precisely, let $i=J(b)$. Unless the negative cap was reached earlier after a positive cap, the uncapped construction reaches it by negative stage $i$. An optional final positive run then finishes $a$, with $2i$ switches in total, using empty stages if needed. For an ending at $B$, let $i=J(b')$. Since $\mathcal A(g_i)\ge a$, the positive cap is reached by positive stage $i+1$, unless it was reached earlier after a negative cap. The following negative stage finishes $b$, with $2i+1$ switches. These are exactly the stated lower bounds. $\square$

For an actual reset start $z\in\{u,v\}$, use the following seed and initial-switch defect, and attach a subscript $z$ to $J$ and $\mathcal A$:

$$
(y_{0,u},\eta_u)=(L,0),\qquad
(y_{0,v},\eta_v)=(0,c_B-\rho_U).
\tag{110.5}
$$

At $v$ there is also the immediate one-edge negative-loop self arrow, of defect $q/2-\rho_U$. Every other first-reset arrow from $v$ starts with the actual switch $s_{BA}$: a negative loop at zero would already be a strict reset. Formula (110.5) includes that switch's loss and its unit duration.

**Lemma 110.2 (Complete signed-arrow formulas).** Put

$$
d_{z,b}=(L-y_{0,z}+bq)\bmod p\in[0,p),
\qquad E_z(n)=J_z(n)-a_0n.
\tag{110.6}
$$

Apart from the immediate self arrow at $v$, the infimum of $\Phi$ over first-reset arrows for each ordered pair of reset profiles is obtained among the following actual arrows, constructed using Lemma 110.1 and then one final strict clipping loop.

For an arrow $z\to u$, take any integer $b\ge0$ and $a=\mathcal A_z(b)$. Its minimum-switch defect is

$$
\Phi_{zu}(b)=
\eta_z+\gamma E_z(b)
-\rho_U\left(\frac{L-y_{0,z}-d_{z,b}}p+1\right)
+\frac{p-d_{z,b}}2.
\tag{110.7}
$$

For an arrow $z\to v$, write $a=\mathcal A_z(b)-k$ and retain exactly those integers $b,k$ satisfying

$$
\begin{gathered}
b\ge0,\qquad 0\le k\le\lfloor L/p\rfloor,\qquad a\ge0,\\
y=L-d_{z,b}-kp\in[0,q),\qquad
\nu=\left\lfloor\frac{L-y}{q}\right\rfloor
=\begin{cases}M&y\le r,\\M-1&y>r.\end{cases}
\end{gathered}
\tag{110.8}
$$

For $b\ge M$ its defect is

$$
\begin{aligned}
\Phi_{zv}(b,k)={}&\eta_z+\gamma E_z(b-\nu)+c_A\\
&-\rho_U\left(h\nu+\frac{L-y_{0,z}-d_{z,b}}p-k+2\right)
+\frac{q-y}{2}.
\end{aligned}
\tag{110.9}
$$

For $b<M$ use the same finite set of admissible $k$ and the exact formula

$$
\Phi_{zv}(b,k)=\eta_z+\gamma J_z(\max(0,b-\nu))
+c_A-\rho_U(a+b+2)+\frac{q-y}{2}.
\tag{110.10}
$$

Proof. A final strict positive clip requires $L-p<y\le L$. The only integer $a$ in this interval is $\mathcal A_z(b)$, and its overshoot is $p-d_{z,b}>0$. In particular, $d_{z,b}=0$ is admissible: the prefix ends at $L$, and the next positive loop clips by the full positive amount $p$. A prefix move landing exactly at $L$ is itself still uncut.

Lemma 110.1 gives $J_z(b)$ switch pairs before this last positive loop. Thus its signed defect is

$$
\eta_z+\gamma J_z(b)-\rho_U(a+b+1)+(p-d_{z,b})/2.
$$

Substitute $a+b=hb+(L-y_{0,z}-d_{z,b})/p$ and use $\gamma a_0=\rho_Uh$ to obtain (110.7).

A final strict negative clip requires $0\le y<q$. Writing $a=\mathcal A_z(b)-k$ gives (110.8); $y\ge0$ implies $k\le\lfloor L/p\rfloor$. The identity

$$
\left\lceil\frac{pa-L+y_{0,z}}q\right\rceil
=\left\lceil b-\frac{L-y}q\right\rceil=b-\nu
$$

shows that its uncut prefix needs $J_z(\max(0,b-\nu))$ pairs and one extra $s_{AB}$ switch. Its final clipping loss is $(q-y)/2$. Including both that extra switch and the final loop gives (110.10), and for $b\ge M$ the same substitution gives (110.9). Equality $y=r$ has $\nu=M$. Equality $y=q$ is excluded, because the final negative loop would only contact zero.

All other uncut prefixes with these counts and final vertex have an even number of additional switches. Each additional pair increases $\Phi$ by $C-2\rho_U=\gamma>0$, including its two units of duration. The minimum-switch prefixes therefore give exactly the infima over all arrows. The immediate $v\to v$ clip was separated in (110.5). This exhausts the arrows without restarting any accumulated score at a reset. $\square$

## 111. Endpoint-orbit jumps and the exact cyclic rank offset

**Lemma 111.1 (Effective two-orbit decomposition).** The normalized step function $\widehat U$ admits an effective decomposition

$$
\widehat U(t)-\alpha
=\kappa\bigl(I(t)-\ell\bigr)+G(t)-G(Tt),
\qquad I=\mathbf1_{[0,\ell]},
\tag{111.1}
$$

outside a finite, exactly known set of points. Here $\kappa\in\mathbb Z$ and $G$ is a bounded periodic piecewise affine function with breakpoints and coefficients in $K$. Each fixed rotation orbit meets the exceptional set only finitely many times, so the discrepancy in (111.1) has a uniformly bounded contribution to every orbit sum. If $\ell\in\mathbb Z+\mathbb Z\omega$, take $\kappa=0$. Otherwise $\kappa$ is minus the sum of the open-cell jumps of $\widehat U$ on $\ell+\mathbb Z\omega\pmod1$.

Proof. By (106.6), every possible discontinuity belongs to one of

$$
\mathcal O_0=\mathbb Z\omega\pmod1,
\qquad \mathcal O_\ell=\ell+\mathbb Z\omega\pmod1.
$$

Combine coincident endpoints before taking jumps. Since $\omega\in K\setminus\mathbb Q$, the pair $1,\omega$ is a rational basis for $K$. Expressing an endpoint difference in this basis decides exactly whether it lies in $\mathbb Z+\mathbb Z\omega$ and, if so, gives its unique integer rotation shift. This also decides whether the two endpoint orbits coincide.

For a collection of jumps $\Delta_j$ at $e+n_j\omega\pmod1$ whose sum is zero, write $s(t)=\{t\}$. The function

$$
-\sum_j\Delta_j s(t-e-n_j\omega)
=-\sum_j\Delta_j\bigl(s(t-e-n_j\omega)-s(t-e)\bigr)
\tag{111.2}
$$

has those jumps, zero slope on its open cells, and zero mean. To express it as a coboundary, define

$$
H_{e,n}(t)=
\begin{cases}
\displaystyle\sum_{j=1}^{n}s(t-e-j\omega)&n>0,\\
0&n=0,\\
\displaystyle-\sum_{j=0}^{-n-1}s(t-e+j\omega)&n<0.
\end{cases}
$$

Direct telescoping gives $H_{e,n}-H_{e,n}\circ T=s(t-e-n\omega)-s(t-e)$. Thus (111.2) is $G_e-G_e\circ T$ with $G_e=-\sum_j\Delta_jH_{e,n_j}$. This is a finite construction.

The sum of all circle jumps of $\widehat U$ is zero. If its endpoint orbits coincide, apply this construction once. If they are distinct, $I$ has open-cell jumps $+1$ at $0$ and $-1$ at $\ell$. For the stated $\kappa$, the jumps of $\widehat U-\kappa I$ sum to zero separately on both orbits. Apply the construction on each orbit and add the two transfer functions. The resulting coboundary has the same jumps and mean as $\widehat U-\alpha-\kappa(I-\ell)$, proving (111.1) on all open cells. Record any different singleton values as a finite exception set. An irrational rotation visits each fixed point at most once, so these exceptions have a uniform total contribution. $\square$

**Lemma 111.2 (Exact rank offset and a finite lift in the balanced case).** Suppose $\kappa=0$ in Lemma 111.1. For each reset seed $z$, set

$$
t_{0,z}=\{(L-y_{0,z})/p\},\qquad
t_{n,z}=\{t_{0,z}+n\omega\}.
\tag{111.3}
$$

Thus $t_{0,u}=0$ and $t_{0,v}=\{\ell+M\omega\}$. One can compute $n_{0,z}$, a rank $j_z\in\{0,\ldots,d-1\}$ and $\beta_z\in K$ such that for every $n\ge n_{0,z}$,

$$
\begin{aligned}
J_z(n)&=J_z(n_{0,z})+
\left\lfloor\frac{T_z(n)+d-1-j_z}{d}\right\rfloor,\\
T_z(n)&=\alpha(n-n_{0,z})+G(t_{n_{0,z},z})-G(t_{n,z}),\\
\beta_z&=\frac{G(t_{n_{0,z},z})-\alpha n_{0,z}+d-1-j_z}{d},\\
E_z(n)&=J_z(n_{0,z})+\beta_z-\frac{G(t_{n,z})}{d}
-\left\{\frac{\alpha n}{d}+\beta_z-\frac{G(t_{n,z})}{d}\right\}.
\end{aligned}
\tag{111.4}
$$

Moreover $E_z(n)$ is represented, on each of finitely many residue classes, by an effective piecewise affine function on a lifted circle, with exact tests for individual endpoint occurrences.

Proof. For a phase $e\in K$, solve $t_{0,z}+n\omega=e\pmod1$ by writing $e-t_{0,z}=a+b\omega$ with $a,b\in\mathbb Q$. The only possible index is $n=b$; test that it is a nonnegative integer and that $a$ is an integer. Apply this test to the coding endpoints $0,\ell$ and all exceptional phases of the constructed coboundary and step function. Choose $n_{0,z}\ge H$ beyond all these actual nonnegative visits, and at least $H+1$ positions after every coding-endpoint visit, so that the preceding $H$ samples exclude that visit. Replay the physical countdown up to $n_{0,z}$. Its state then belongs to the regular invariant image $S(pt_{n_{0,z},z})$ from Lemma 106.2, and all its future samples and preceding regular windows remain regular.

List the $d$ paths in ascending order of their countdown states at this position, and let $j_z$ be the number of paths preceding the actual path. Lemma 106.3 proves a fixed cyclic visitor order: at a global visit, the first path moves to the end; between visits their order is preserved. The actual path consequently makes its first visit at global visit number $j_z+1$, and then at $j_z+1+d,j_z+1+2d,\ldots$. If $N$ global visits have occurred, its count is exactly

$$
\#\{k\ge0:j_z+1+kd\le N\}
=\left\lfloor\frac{N+d-1-j_z}{d}\right\rfloor.
\tag{111.5}
$$

The formula also gives zero at $N=0$. On the segment $[n_{0,z},n)$ the number $N$ is precisely $\sum_{k=n_{0,z}}^{n-1}\widehat U(t_{k,z})$: the $d$ paths exhaust the invariant image, and at most one is at zero. This derives the offset $d-1-j_z$, rather than replacing the visit count by an unspecified bounded error. In the balanced case the coboundary telescopes on this entire segment, giving $T_z(n)$ and then all of (111.4).

For the lift, compute $A,B\in\mathbb Q$ with $\alpha=A+B\omega$. Choose a positive integer $P$ such that

$$
P/d\in\mathbb Z,\qquad AP/d\in\mathbb Z,\qquad BP/d\in\mathbb Z.
\tag{111.6}
$$

This is possible by clearing the two rational denominators and multiplying by $d$. For $n\equiv a\pmod P$, put $s_{n,z}=\{(t_{0,z}+n\omega)/P\}$. Then

$$
t_{n,z}=\{Ps_{n,z}\},\qquad
\left\{\frac{\alpha n}{d}\right\}
=\left\{\frac{Aa}{d}+\frac{BP}{d}s_{n,z}-\frac{Bt_{0,z}}d\right\}.
\tag{111.7}
$$

Indeed the omitted multiples of $AP/d$ and $BP/d$ are integers. On each residue class, increasing $n$ by $P$ increases the lifted phase by $\omega\pmod1$; every tail is therefore dense on that circle. Substitution in (111.4) gives a finite piecewise affine expression, after partitioning at the breakpoints of $G$ and of the fractional parts. All its constants and breakpoints lie in $K$.

A lifted singleton $s_*$ is not justified by density. Write

$$
Ps_*-t_{0,z}=a_*+b_*\omega,\qquad a_*,b_*\in\mathbb Q.
\tag{111.8}
$$

It is reached exactly when the unique candidate $n=b_*$ is an integer in the required tail and residue class and $a_*\in P\mathbb Z$. This follows by equating rational and irrational coefficients in $t_{0,z}+n\omega=P(s_*+k)$, $k\in\mathbb Z$. The same calculation handles every singleton generated by the lifted partition. $\square$

## 112. Balanced jumps: exact lifted infima and equality to the benchmark

**Theorem 112.1 (Finite arrow-infimum decision when jumps balance).** Under (110.1), if $\kappa=0$, the four actual first-reset-arrow infima

$$
I_{zz'}=\inf\{\Phi(w):w\text{ is a first-reset arrow }z\to z'\},
\qquad z,z'\in\{u,v\},
\tag{112.1}
$$

are exactly computable in $K$. There is a reset cycle of strictly negative defect if and only if

$$
I_{uu}<0\quad\hbox{or}\quad I_{vv}<0
\quad\hbox{or}\quad I_{uv}+I_{vu}<0.
\tag{112.2}
$$

If none holds, $V_R=-\rho_U$, with exact field coordinates computable in finite time. Equality to zero in these tests is allowed, whether or not an infimum is attained.

Proof. First compute the tails in Lemma 111.2. Choose an integer $b_*$ so large that for both seeds $b_*-M\ge n_{0,z}$ and $\mathcal A_z(b)\ge\lfloor L/p\rfloor$ for all $b\ge b_*$. The latter condition is effective because $\mathcal A_z$ is nondecreasing and unbounded. Replay all candidates with $b<b_*$ using Lemmas 110.1–110.2, including $b<M$ and the immediate $v\to v$ arrow. Only finitely many $k$ are permitted at each $b$.

For each seed and residue $b\pmod P$, substitute (111.4) and (111.7) into (110.7)–(110.9). For a negative clip, split into the finitely many integers $0\le k\le\lfloor L/p\rfloor$ and $\nu\in\{M-1,M\}$. The term $E_z(b-\nu)$ uses the same lifted formulas with phase $\{s-\nu\omega/P\}$ and residue $b-\nu\pmod P$. Partition the lifted circle at every breakpoint of these expressions and at every boundary of the physical windows in (110.8). In particular, retain $d_{z,b}=0$, include $y=r$ in the branch $\nu=M$, and exclude $y=q$.

On every nonempty open cell the relevant defect is affine in $s$. The fixed-residue orbit is dense on that cell, so its exact infimum is the smaller of the two one-sided affine endpoint limits. These limits count even when the endpoint itself is excluded. Evaluate singleton cells only after the exact orbit test (111.8); if a singleton is reached, evaluate its actual physical arrow, including all weak and strict inequalities. Every small index has already been replayed. This gives finitely many values in $K$, whose minimum is $I_{zz'}$. The infima are finite, since (111.4) bounds both discrepancies and all other terms in Lemma 110.2 are bounded. All four arrow types are nonempty: saturating legal ascents or descents and actual switches provide them.

A simple cycle on two reset profiles is a self arrow or a pair of oppositely oriented arrows. An arrow with negative defect exists exactly when its infimum is negative. Independently choosing the two opposite arrows shows the analogous statement for their sum: if the sum of the infima is negative, approximate each within less than half the strict negative margin to obtain an actual negative cycle. If the sum is nonnegative, every such sum of actual defects is nonnegative. Thus (112.2) is exact even at zero and for unattained infima. Extra switch pairs cannot improve it, by Lemma 110.2. A general reset cycle decomposes into simple ones, so testing the simple cycles suffices.

Suppose no strict test passes. Fix an effective uncut slope $\rho_\varepsilon<\rho_U$ and constant $K_\varepsilon$ from (107.3). Every reset cycle has nonnegative defect also at $\rho_\varepsilon$. For any original word, remove simple reset cycles as in Lemma 100.1. Its prefix through the first reset and its at-most-one remaining reset arrow each satisfy the lower estimate with error $K_\varepsilon+\rho_\varepsilon$; its final uncut tail has error $K_\varepsilon$. Consequently

$$
D(w)\ge\rho_\varepsilon|w|-(3K_\varepsilon+2\rho_\varepsilon)
\tag{112.3}
$$

for every word, including words with missing pieces or no reset. Taking horizon limits at fixed width and then $\varepsilon\downarrow0$ gives a loss lower bound $\rho_U$. The physical greedy word attains that rate by Theorem 107.1. The bounded terminal correction (100.1) therefore gives $V_R=-\rho_U$ for the original offline problem. Its exact coefficients are obtained from (110.2). No attainment of an arrow infimum was used. $\square$

## 113. Unbalanced jumps force an actual strict reset witness

**Theorem 113.1 (Strict improvement in the unbalanced branch).** Under (110.1), if $\kappa\ne0$ in Lemma 111.1, at least one actual first-reset self arrow based at $u$ or $v$ has strictly negative defect. In particular $V_R>-\rho_U$. Enumeration of physical closed words from these seeds finds a strict witness in finite time.

Proof. Here $\mathcal O_0$ and $\mathcal O_\ell$ are distinct, so $\ell\notin\mathbb Z+\mathbb Z\omega$. Suppose, to obtain a contradiction, that every self arrow at both seeds has nonnegative defect.

For every $b\ge0$, Lemma 110.2 gives an actual $u\to u$ arrow with $a=\mathcal A_u(b)$. In (110.7) its defect is $\gamma E_u(b)$ plus a uniformly bounded phase term. Since $\gamma>0$, the assumed nonnegativity implies a uniform lower bound on $E_u(b)$.

For every sufficiently large $b$, choose at $v$ the counts

$$
a=\lceil bq/p\rceil,\qquad y=ap-bq\in[0,p)\subset[0,q).
\tag{113.1}
$$

Lemma 110.1 constructs an uncut prefix to $(B,y)$ after the initial $s_{BA}$, and its last negative loop strictly clips to $v$. This is an actual first-reset self arrow. Expressing $a=\mathcal A_v(b)-k$ gives an admissible bounded $k$ in (110.8). Its defect (110.9) is $\gamma E_v(b-\nu_b)$ plus a uniformly bounded term, where $\nu_b\in\{M-1,M\}$. Thus $E_v(b-\nu_b)$ is bounded below. Since every increment of $J_v$ is zero or one, shifting its argument by at most $M$ changes $E_v$ by a uniformly bounded amount. This gives a lower bound on $E_v(b)$ as well; the finitely many omitted indices do not matter.

Apply cyclic fairness (106.8) to the actual initial-zero countdowns. For either seed, $E_z(n)$ differs by a uniform constant from

$$
\frac1d\sum_{j=0}^{n-1}\bigl(\widehat U(t_{0,z}+j\omega)-\alpha\bigr).
\tag{113.2}
$$

In (111.1) the transfer function is bounded and the exceptional phases have a uniformly bounded total contribution. Therefore the forward sums of

$$
f(t)=\kappa\bigl(I(t)-\ell\bigr)
\tag{113.3}
$$

are bounded below from both $0$ and $\ell+M\omega\pmod1$. Shifting the second seed back by $M$ steps changes any length-$n$ sum by at most $2M\|f\|_\infty$, so these lower bounds hold from $0$ and from $\ell$.

The closed-interval indicator is invariant under $t\mapsto\ell-t\pmod1$, including both endpoints. Hence $f(\ell+j\omega)=f(-j\omega)$. With

$$
S_n^+=\sum_{j=0}^{n-1}f(j\omega),\qquad
S_n^-=\sum_{j=-n}^{-1}f(j\omega),
\tag{113.4}
$$

both sequences are bounded below: the forward sum from $\ell$ differs from $S_n^-$ by $f(0)-f(-n\omega)$, a bounded endpoint term.

They are also bounded above. To see this without presupposing a bounded-remainder theorem, let $Q$ tend through convergent denominators for $\omega\bmod1$. The finite-interval estimate proved in (107.4), applied to the interval $[0,\ell)$ plus its singleton correction at $\ell$, gives a uniform bound $|S_Q^+|,|S_Q^-|\le W_f$. This holds for the negative block as well because the denominator estimate is uniform in its starting phase.

Fix $n$ and take $Q>n$. The block on indices $Q-n,\ldots,Q-1$ is $S_Q^+-S_{Q-n}^+$, which has a uniform upper bound from the denominator estimate and the lower bound already proved. Since $Q\omega\to0\pmod1$, that block approaches the samples defining $S_n^-$ except possibly at the two endpoints of $I$. Each endpoint can occur at most once among the fixed $n$ samples; their total discrepancy is at most $2|\kappa|$. This proves an upper bound for $S_n^-$ independent of $n$. Likewise the block on indices $-Q,\ldots,-Q+n-1$ is $S_Q^--S_{Q-n}^-$ and approaches $S_n^+$ with the same bounded endpoint allowance. It proves a uniform upper bound for $S_n^+$. This argument requires no convergence choice for the endpoint values themselves.

Divide by the nonzero integer $\kappa$. The forward sums of $F=I-\ell$ from $0$ are now bounded absolutely, say by $B_0$. For any starting phase $j\omega$, $j\ge0$, a length-$n$ sum is the difference of two such prefixes, so is bounded absolutely by $2B_0$. These starting phases are dense. For an arbitrary phase $t$ and fixed $n$, approximate $t$ by them. All $n$ sampled values converge except possibly the at-most-two exact endpoint hits. Their contribution adds at most two, uniformly in $n$. Thus every length and every starting phase have one common absolute bound.

Define the bounded measurable function

$$
g(t)=\limsup_{n\to\infty}\sum_{j=0}^{n-1}F(T^jt).
\tag{113.5}
$$

Removing the first term in the sum gives $g(Tt)=g(t)-F(t)$. Therefore $v(t)=\exp(2\pi i g(t))$ has modulus one and satisfies

$$
v(Tt)=\exp(2\pi i\ell)\,v(t).
\tag{113.6}
$$

Since $v$ is a nonzero bounded measurable function on the circle, completeness of the integer Fourier basis in $L^2$ gives some $j\in\mathbb Z$ with $\widehat v(j)\ne0$. The $j$-th coefficient of $v\circ T$ is $\exp(2\pi i j\omega)\widehat v(j)$. Equation (113.6) forces $\exp(2\pi i\ell)=\exp(2\pi i j\omega)$, that is, $\ell\in\mathbb Z+\mathbb Z\omega$. This contradicts the distinct endpoint orbits. The required interval bounded-remainder necessity has thus been proved directly, including its endpoint convention.

Consequently at least one of the actual self arrows used above has $\Phi<0$. It is a legal closed physical word with a strict clip and rate below $\rho_U$. Both reset profiles are finitely accessible from either prescribed Alice start, by §100. Repetition and (100.1) give strict improvement for the original value. Enumerating legal closed reset words by increasing length, with exact loss and profile equality, must eventually find such a witness. $\square$

## 114. A terminating exact-coordinate algorithm at every physical width

**Theorem 114.1 (Unconditional exact output for the two-component family).** For every physical two-component parameter tuple of §100 in $K$, with $L=2R>0$, there is a terminating algorithm that returns the two rational coefficients of $V_R\in\mathbb Q(\sqrt2)$. In particular, in (110.1) the algorithm decides $V_R=-\rho_U$ versus $V_R>-\rho_U$, and returns exact coordinates in both branches. In the strict branch it also returns an eventually periodic optimizing original Alice word after a finite access prefix.

Proof. Here is the full low-remainder procedure. Compute $H,d,\widehat U,\alpha,a_0,\rho_U$ by §§106–107, using exact arithmetic and the terminating regular-rank test of Lemma 106.2. Compute the endpoint-orbit jumps and $\kappa$ by Lemma 111.1.

If $\kappa=0$, compute the four infima by Theorem 112.1, including its finite initial replay, one-sided limits on open cells, actual singleton tests, and all physical endpoint inequalities. If none of the three strict tests (112.2) passes, return the exact coefficients of $-\rho_U$. This is a finite equality certificate, rather than a nonterminating search for an improvement.

If a strict test passes, or if $\kappa\ne0$, enumerate positive-length closed physical words from $u$ and $v$ until a word with exact rate $\mu<\rho_U$ is found. Theorems 112.1 and 113.1 respectively prove termination of this search in the two cases. A closed uncut word cannot have such a rate: applying (107.3) to its arbitrary repetitions and then taking $\varepsilon\downarrow0$ gives rate at least $\rho_U$. Thus the witnessed word necessarily contains a strict clip.

Choose, by exact sequential testing, $0<\varepsilon<a_0$ with $\mu<\rho_\varepsilon<\rho_U$. This search terminates since the explicit $\rho_\varepsilon$ in (107.3) increases to $\rho_U$ as $\varepsilon\downarrow0$. Compute its uniform $K_\varepsilon$ and set

$$
N=\left\lfloor\frac{2(K_\varepsilon+\rho_\varepsilon)}
{\rho_\varepsilon-\mu}\right\rfloor.
\tag{114.1}
$$

Apply Lemma 100.1: enumerate all legal positive-length physical words of length at most $N$ from each reset seed that return to that same profile. Exact minimization of $D(w)/|w|$ returns the global loss rate $\lambda$ and a minimizing closed word. Return the rational coefficients of $-\lambda$. Proposition 104.1 supplies an exact finite dynamic program if desired. The access prefix, repeated word, unfinished-period bound and (100.1) prove convergence of its payoff rate to $V_R$ along every sequence of original horizons, with the original free Bob endpoints. No alteration of the physical width or stopping convention is involved.

Every finite arithmetic step is in $K$: orbit membership uses its rational basis $1,\omega$, and field comparisons, integer floors and conversion to the basis $1,\sqrt2$ are exact as in §104. The searches are terminating for the reasons proved above; no polynomial bound on their length is claimed.

For the other widths, use the already terminating algorithms: rational $p/q$ and irrational widths $L<p+q$ use Theorem 99.1 in Continuation I; irrational residuals $r\ge p$ use Theorem 101.1, including $L=p+q$; and $r=0$, $M\ge2$, uses Theorem 103.1. The cases $M=0$ and $M=1$, $r<p$, fall below $p+q$. The only remaining irrational case is (110.1), now solved above. This proves exact coordinate output at every width of this specified physical family. $\square$

## 115. Exact decision of periodic attainment

**Theorem 115.1 (Periodic attainment at every width).** In the physical two-component family of §100, one can decide whether an eventually periodic original Alice word attains the exact value from either prescribed start. An affirmative decision gives a terminating search for an attaining word and its finite access prefix.

Proof. The rational, thin-width, high-remainder and zero-remainder cases use Theorems 99.1, 101.1 and 103.1. In the remaining low-remainder range, strict improvement over the uncut benchmark yields a minimizing reset cycle by Lemma 100.1. It remains to consider equality to the benchmark. This is in the balanced-jump branch, where each ordered pair of reset profiles has a finite calculation of its arrow-defect infimum.

In that calculation record whether the infimum is attained. Finite prefix candidates and reachable singleton cells attain their evaluated defects. Every open interval of a lifted residue-class partition contains actual orbit points. If the affine defect is constant on that interval, such points attain its value. If the affine defect has nonzero slope, its infimum is a one-sided endpoint limit and every point of the open interval has strictly larger defect. Take the minimum of the finitely many contributions and check whether a minimizing contribution is attained. This characterizes attainment in the original arrow family. For each fixed target the minimal switch count is realized by the capped greedy prefix, and each extra switch pair increases the defect by a strictly positive amount.

At equality to the benchmark, every simple reset cycle has nonnegative defect. A zero-defect self cycle exists exactly when its arrow infimum is zero and attained. A zero-defect two-arrow cycle exists exactly when both directions are present, their infima sum to zero, and both infima are attained. A closed reset walk of zero defect decomposes into simple cycles, each of which then has zero defect.

For a closed physical uncut word, displacement gives $ap-bq=0$ for its two loop counts. In the irrational case this forces $a=b=0$. Every positive-length closed word of this type switches only and loses $C/2$ per edge, strictly above the uncut benchmark. By the clipped-translation composition argument of Theorem 102.1, an eventually periodic Alice control eventually has a periodic physical profile. An attaining period must therefore include a strict clip and yield a zero-defect reset walk. Conversely a zero-defect reset cycle can be reached by an actual finite prefix and repeated. Formula (100.1) bounds the terminal correction throughout. This proves the decision. If the decision is affirmative, enumerate physical closed reset words until an equality witness is found, and use the finite access construction of Lemma 100.1. $\square$

## 追加锚（本行以下为增补区）

## 116. Finite precision with exact per-edge baselines

This append starts from Theory `f1c7ea9d6675129f7e58d0ed9fa04b03b1f1bd9d`, after §115.
It treats arbitrary primitive graph pairs, extending the finite-precision conclusions beyond the two-component family of §§100–115.
The exact-output obstruction in the original volume's Theorem 22.1 and the separate field-membership question are distinguished in §120.

**Theorem 116.1 (Finite-precision value and a physical periodic schedule).**
Let Alice's $H$ and Bob's $G$ be finite primitive directed multigraphs, with $d=|V(G)|$.
Write $P(e,f)\in K=\mathbb Q(\sqrt2)$ for the payoff of an actual Alice edge $e$ and Bob edge $f$, in the positive real embedding.
Alice's start is prescribed or freely chosen; both Bob endpoints and Alice's terminal vertex are free.
For a legal Alice word $w$, put $F(w)=\min_q\sum_t P(e_t,f_t)$, minimizing over entire legal Bob walks of the same length.
Let $A_n$ maximize $F(w)$ over the permitted length-$n$ Alice words.
Choose an effective positive integer $b$ such that every ordered Bob vertex pair admits a walk of exactly $b$ edges, and set

$$
c_e=\min_{f\in E(G)}P(e,f),\qquad
W=\max_{e\in E(H)}\bigl(\max_f P(e,f)-c_e\bigr).
\tag{116.1}
$$

For every $h\in K$, $h>0$, an algorithm returns $\lambda\in K$, an interval $[\lambda,\lambda+h]$ containing $V=\lim_n A_n/n$,
and a legal eventually periodic original Alice word with exactly computable original rate $\rho\in K$ satisfying

$$
\lambda\le\rho\le V\le\lambda+h,\qquad 0\le V-\rho\le h.
\tag{116.2}
$$

Its finite state graph has at most

$$
N=|V(H)|\,d\bigl(1+b\lfloor W/h\rfloor\bigr)^{d-1}
\tag{116.3}
$$

vertices. The access prefix has length at most $N-1$ and the positive period at most $N$.
The algorithm also returns the finite Bellman upper certificate of Proposition 117.1.
All $c_e$ are retained exactly; their magnitudes do not enter (116.3).

**Proof.** Put $L=\lfloor W/h\rfloor$ and round only the within-edge variation:

$$
u_e(f)=\left\lfloor\frac{P(e,f)-c_e}{h}\right\rfloor\in\{0,\ldots,L\},
\qquad \widehat P(e,f)=c_e+h u_e(f).
\tag{116.4}
$$

For every actual edge pair, $0\le P(e,f)-\widehat P(e,f)<h$.
Thus, for every fixed nonempty Alice word, with $\widehat F$ its rounded offline payoff,

$$
\widehat F(w)\le F(w)<\widehat F(w)+|w|h.
\tag{116.5}
$$

These inequalities survive the maximum over legal words; no exchange of player order is made.
For the integer costs $u_e$, start the Bob endpoint row at $\mathbf0$ and update by

$$
(B_ex)_j=\min_{f:i\to j}(x_i+u_e(f)),\qquad
m_e(x)=\min_j(B_ex)_j,\qquad T_e x=B_ex-m_e(x)\mathbf1.
\tag{116.6}
$$

Every coordinate is finite because each Bob vertex has an incoming edge.
The identity $B_e(x+a\mathbf1)=B_ex+a\mathbf1$ makes this normalization exact.
The normalized rows have nonnegative integer entries and at least one zero.
Before time $b$, every terminal vertex has a backward walk of the required length, so the raw row at time $n<b$ lies in $[0,nL]^d$.
At time $n\ge b$, take a minimizing vertex of the raw row at time $n-b$.
Every terminal vertex can be reached from it in exactly $b$ steps, at extra cost at most $bL$; nonnegative costs give the corresponding lower bound by that old minimum.
After subtracting the new minimum, every coordinate therefore lies in $[0,bL]$.
This argument uses sparse primitivity, without introducing any missing Bob edges.
Choosing a distinguished zero coordinate bounds the number of normalized rows by $d(1+bL)^{d-1}$.

Enumerate the reachable states $s=(v,x)$, starting from $(v,\mathbf0)$ for each permitted Alice start.
For each actual edge $e:v\to v'$, retain the transition to $(v',T_ex)$ with weight

$$
w(s,e)=c_e+h m_e(x).
\tag{116.7}
$$

Parallel physical edges retain their identities. Additive homogeneity shows that the sum of these weights along any word is exactly $\widehat F(w)$, with the terminal minimum already taken.
Let $\lambda$ be the maximum cycle mean in this reachable graph, taking the union for multiple starts.
There is a reachable cycle because arbitrarily long legal Alice walks exist.
Deleting cycles bounds every length-$n$ path's weight above by $n\lambda+O(1)$.
A simple access path to a maximizing simple cycle, followed by its repetitions, has weight $n\lambda+O(1)$ at every horizon, including unfinished circuits.
Hence the rounded horizon optimum divided by $n$ converges to $\lambda$.
Equation (116.5) gives $\lambda\le\liminf A_n/n\le\limsup A_n/n\le\lambda+h$.
Applying the construction for arbitrarily small positive rational $h$ proves existence of $V$ and its stated interval.

The chosen cycle projects to a closed word of actual Alice edges, of length $r\le N$.
Following its access prefix and repeating this word is a fixed legal original schedule.
To compute its original rate, form the original min-plus period matrix $M$: $M_{ij}$ is the minimum original cost of a length-$r$ Bob walk from $i$ to $j$ paired with that period, or $+\infty$ if absent.
The prefix leaves a finite original endpoint row $a$, since Bob starts freely and has no vertex without incoming edges.
Every row of $M$ has a finite entry, so its finite-entry graph contains a cycle.
At block horizons the payoff is $\min_{i,j}(a_i+(M^{\otimes k})_{ij})$.
Cycle deletion bounds this below by $k\mu+O(1)$, where $\mu$ is the minimum cycle mean of that graph.
Starting on a minimizing cycle and following it for $k$ block steps gives the matching upper bound; all $a_i$ are finite.
Incomplete blocks contribute bounded cost because their lengths are bounded and every Bob vertex has an outgoing edge.
Thus $\rho=\mu/r\in K$ is the original rate, computable exactly, and (116.5) gives $\rho\ge\lambda$.
The schedule's horizon payoffs are bounded by $A_n$, so $\rho\le V$.
The simple access and cycle lengths give the claimed bounds. $\square$

## 117. A finite Bellman certificate for the original offline upper bound

**Proposition 117.1 (Reachable-state upper certificate).** In Theorem 116.1 one can compute $J(s)\in K$ for every reachable state such that every transition $s\xrightarrow{e}t$ satisfies

$$
w(s,e)\le\lambda+J(s)-J(t).
\tag{117.1}
$$

For every nonempty legal original Alice word of length $n$, with induced rounded trajectory $s_0,\ldots,s_n$,

$$
F(w)<n(\lambda+h)+J(s_0)-J(s_n).
\tag{117.2}
$$

The reachable transition table, its edge weights, a maximizing cycle with access, and these finitely many inequalities certify both endpoints of the value interval.

**Proof.** Give each edge excess $w-\lambda$.
No cycle in the reachable graph has positive excess.
Let $J(s)$ be the maximum total excess over paths starting at $s$, including the empty path.
Removing a repeated-state cycle cannot decrease excess, so the maximum occurs on a simple path and is finite.
Finite longest-path relaxation computes it exactly in $K$.
Prepending $s\xrightarrow{e}t$ to a maximizing path from $t$ gives (117.1).
Telescoping along the rounded trajectory and applying (116.5) gives (117.2).
The graph includes every transition from its reachable states; cycles outside this graph are irrelevant.
For multiple starts, use their reachable union and retain each initial $J(s_0)$.
The finite potentials give a uniform $O(1)$ terminal term, while the witnessed cycle gives the rounded lower rate $\lambda$.
The original Bob terminal vertex remains free throughout. $\square$

## 118. Optional Bob gauge and an attaining optimal range

**Proposition 118.1 (Gauge refinement).** For any supplied $U\in K^{V(G)}$, replace each payoff by

$$
P^U(e,f:i\to j)=P(e,f)+U_i-U_j.
\tag{118.1}
$$

The value and every eventually periodic schedule's limiting rate are unchanged.
Theorem 116.1 and Proposition 117.1 apply with the exact baselines and range of $P^U$.
For the ungauged original payoff, the right side of (117.2) acquires only $\operatorname{osc}(U)=\max_iU_i-\min_iU_i$.
There is an effective gauge in $K$ minimizing this range among all real gauges.

**Proof.** Along each actual Bob walk the added terms sum to $U_{\rm initial}-U_{\rm final}$, of absolute value at most $\operatorname{osc}(U)$.
The same uniform bound holds after the offline minimum and Alice's maximum.
Division by the horizon proves invariance, and the finite-word bound gives the stated certificate correction.
For optimization, fix one $U_i=0$ and solve the finite linear system

$$
0\le P(e,f:i\to j)+U_i-U_j-c_e\le W,\qquad W\ge0.
\tag{118.2}
$$

The feasible set is a nonempty polyhedron over $K$.
Finite linear elimination projects it to a nonempty closed polyhedron on the $W$ axis, bounded below by zero.
Its minimum lies in $K$; exact back-substitution supplies attaining $U,c_e\in K$.
Replace each $c_e$ by the actual minimum of the gauged payoffs: all inequalities remain valid.
Thus the minimum is precisely the best per-edge range, and the rounded graph uses it.
This optional exact linear program is separate from the graph complexity bound below. $\square$

## 119. Arithmetic and the fixed-Bob-size complexity bound

**Corollary 119.1 (Effective, offset-independent state bound).** For fixed $d$, the construction from the original input or a supplied gauge runs in time polynomial in $1+W/h$ and the input bit length.
This is a numerical, potentially pseudo-polynomial bound, rather than a polynomial bound in the binary length of $W/h$.
The state count is independent of additive baselines, while arithmetic time still depends on their bit lengths.

**Proof.** A primitive exponent $b$ can be bounded in terms of $d$ alone: take $b=1$ for $d=1$, and use $b\le(d-1)^2+1$ for $d\ge2$.
Reachable-state enumeration, maximum-cycle-mean algorithms, finite Bellman relaxation, and the original period product require polynomially many operations in the resulting graph size and input size.
Exact signs, including zero, and floors are effective in $K$: rational coefficients determine zero, and comparison of opposite-signed terms reduces to rational square comparisons.
The row coordinates have $O(\log(2+bL))$ bits.
The weights $c_e+h m_e(x)$, path sums, cycle means and potentials have polynomial bit length: a common denominator for the finitely many input field coefficients suffices for sums, and cycle averaging adds only integer length denominators.
All finite minima select elements of $K$ and all cycle means remain in $K$.
These observations give the claimed bit complexity without quantizing the $c_e$. $\square$

## 120. Exact-output boundary, sources and finite evidence

**Remark 120.1 (Approximation, exact output and membership).** The construction computes $V$ as a real to any prescribed accuracy.
For a queried $t\in K$ with $V\ne t$, successive shrinking intervals eventually certify the strict comparison; equality need not terminate.
The original volume's [Theorem 22.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#22-undecidability-of-exact-value-with-a-fixed-payoff-alphabet) already proves that no general terminating exact-output algorithm with decidable zero comparison exists, even on its fixed-alphabet, complete nine-state Bob family and even under the promise $V\in K$.
Finite-precision computability therefore does not yield effective extraction of exact field coordinates.
Whether every arbitrary primitive input has $V\in K$ is a separate membership question, unresolved by this append and by that hardness theorem.
The exact algorithms of §§114–115 concern their specified physical two-component family.

**Evidence 120.2 (Supplied sparse-Bob replay).** Take Bob vertices $0,1$ and ordered edges $(0,0),(0,1),(1,0)$. Alice has one vertex with loops $0,1$. In that Bob edge order the payoff rows are $C+(0,13/20,17/31)$ and $C+(7/20,1/20,9/20)$, where adding $C$ adds it to each entry. At $h=1/10$ the rounded recurrence has four reachable states. The original period $(1,1)$ has the rate below. Direct enumeration of both Bob endpoints checked all 510 original words through length eight.
Its exact offset and lower endpoint are

$$
C=\frac{16874964790238189792724113069965313}{13},\qquad
\lambda=C+\frac14=\frac{67499859160952759170896452279861265}{52}.
\tag{120.1}
$$

The recorded original period rate equals this $\lambda$; the recorded gap certificate is $1/10$, not a claim of zero optimality gap.
The general state bound follows from the sparse normalization argument of Theorem 116.1.

## 追加锚（本行以下为增补区）

## 121. A primitive three-state lift with exact finite horizons

**Batch navigation.** On read-only Theory `bb001b7bd06e074b114c507721edf26358339bd0`, this batch follows §120 without revising existing claims.
It strengthens the supplied colleague's asymptotic block-lift theorem to exact optima at every physical horizon, from both prescribed copies.
All Bob endpoints and Alice's terminal vertex remain free; the extra Bob state remains observable at odd horizons.

**Theorem 121.1 (Exact finite-horizon block lift).** Let $H$ be a finite primitive directed multigraph, with arbitrary matrices $Q_e\in K^{2\times2}$, $K=\mathbb Q(\sqrt2)$.
For $F_Q(s)_j=\min_i(s_i+Q(i,j))$, let $W_2(w)=\min F_{Q_{e_n}}\cdots F_{Q_{e_1}}(0,0)$ and $A_n^v=\max_{w:v,\ |w|=n}W_2(w)$, including $A_0^v=0$.
Set

$$
q_{\min}=\min_{e,i,j}Q_e(i,j),\quad q_{\max}=\max_{e,i,j}Q_e(i,j),\quad
B=\max_{e,i}|Q_e(i,0)-Q_e(i,1)|,\quad
\Delta=\max(1,|q_{\min}|,|q_{\max}|,B),\quad T\in K,\ T\ge4\Delta+4.
\tag{121.1}
$$

Replace each Alice vertex by $A_v,B_v$. For every $e:v\to u$, insert $a_e:A_v\to B_v$ and $b_e:B_v\to A_u$.
At one chosen $A_{v_*}$ add a poison loop $p$. Bob is complete on $0,1,2$, including loops.
With $\sigma(0)=2,\sigma(1)=0,\sigma(2)=1$, assign the physical matrices

$$
C(i,k)=\begin{cases}0&k=\sigma(i),\\T&\text{otherwise},\end{cases}\qquad
D_e(k,j)=\begin{cases}Q_e(i,j)&k=\sigma(i),\ i,j\in\{0,1\},\\T&\text{otherwise},\end{cases}\qquad P(i,j)=-T
\tag{121.2}
$$

to $a_e,b_e,p$, respectively. Write $\widetilde A_t^{X_v}$ for the maximum literal three-state offline payoff from $X_v$, starting Bob's row at $(0,0,0)$.
The lifted Alice graph is primitive, and

$$
\widetilde A_t^{A_v}=A_{\lfloor t/2\rfloor}^v\quad(t\ge0),\qquad
\widetilde A_t^{B_v}=A_{\lceil t/2\rceil}^v\quad(t\ge1),\qquad
\widetilde A_0^{B_v}=0.
\tag{121.3}
$$

Every finite-horizon maximizing word avoids poison. These identities require no bound on the number of distinct base matrices.

**Proof.** Strong connectivity follows by realizing base walks in two edges; the poison loop makes the period one.
For a boundary row $S=(s_0,s_1,s_2)$ with $s_2\ge m=\min(s_0,s_1)$, direct min-plus multiplication gives

$$
(F_{D_e}F_C S)_{0,1}=F_{Q_e}(s_0,s_1),\qquad
(F_{D_e}F_C S)_2=m+T,\qquad
\min F_CS=m,\qquad F_PS=(m-T)\mathbf1.
\tag{121.4}
$$

Indeed the designated source-$i$ path costs $s_i+Q_e(i,j)$ for $i,j\in\{0,1\}$.
A path using an undesignated $C$ entry costs at least $m+T+q_{\min}$; the designated source-$2$ path costs at least $m+T$.
Both exceed an available designated active cost, at most $m+q_{\max}$, by (121.1).
Every entry of column $2$ of $D_e$ is $T$, while the permutation zeros of $C$ preserve the whole-row minimum.
The new active minimum is at most $m+q_{\max}<m+T$, so the boundary cone is invariant; it contains zero and every poison output.
The active spread after a block is at most $B$ by comparison of the two columns using the same minimizing source.

For legal base concatenations, splitting any Bob walk gives the free-endpoint superadditivity

$$
W_2(uv)\ge W_2(u)+W_2(v),\qquad A_{n+j}^v\ge A_n^v+jq_{\min}\quad(n,j\ge0).
\tag{121.5}
$$

For the second inequality, extend a best length-$n$ word by any legal $j$-edge continuation; one exists because $H$ has no sinks, and every such continuation has payoff at least $jq_{\min}$.
No superadditivity of the prescribed-start maxima themselves is assumed.

From $A_v$, a word has $n$ complete blocks, $p$ poison loops and a possible final first half, of length $t=2n+p+\delta$, $\delta\in\{0,1\}$.
Each $a$ edge has the same matrix, and $B_v$ is shared: $a_e$ may be followed by any $b_f$ with source $v$.
Project blocks using their $b_f$ labels, not their irrelevant first-half labels.
Cut this legal base word into pieces $u_0,\ldots,u_p$ at poison occurrences, allowing empty pieces.
Homogeneity and (121.4) yield

$$
W_3(w)=\sum_{r=0}^pW_2(u_r)-pT\le W_2(u_0\cdots u_p)-pT\le A_n^v-pT.
\tag{121.6}
$$

Let $N=\lfloor t/2\rfloor=n+j$, where $j=\lfloor(p+\delta)/2\rfloor$ satisfies $0\le j\le p$.
A best legal base word of length $N$ lifts without poison to exactly $t$ edges, adding a legal first half if $t$ is odd, with payoff $A_N^v$.
By (121.5),

$$
W_3(w)\le A_N^v-pT-jq_{\min}\le A_N^v-p\bigl(T-|q_{\min}|\bigr).
\tag{121.7}
$$

The gap is strictly positive for $p>0$. This proves the first identity, including $t=0$.

From shared $B_v$, fix the first actual edge $b_e$, $e:v\to u$.
Its output from $(0,0,0)$ is exactly $(F_{Q_e}(0,0)_0,F_{Q_e}(0,0)_1,T)$, since every active column has minimum below $T$.
Thus it enters the same cone with the exact one-edge base row, rather than only a bounded prefix error.
After $n$ further complete blocks, $p$ poisons and a possible final first half, $t=1+2n+p+\delta$.
The segment calculation (121.6) applies with $u_0$ containing this fixed first $e$; all subsequent base blocks concatenate legally to it.
It gives $W_3(w)\le A_{n+1}^v-pT$ after maximizing over $e$.
Now $N=\lceil t/2\rceil=n+1+j$, $j=\lfloor(p+\delta)/2\rfloor\le p$, so (121.5) gives the same strict bound (121.7).
Conversely, a best length-$N$ base word starts with some $e$: use its initial $b_e$, then lift the remaining edges in full, appending a first half exactly when $t$ is even.
This realizes $A_N^v$ in $t$ edges. At $t=0$ the empty word has value zero. $\square$

## 122. Exact values and eventual periodic attainment

**Corollary 122.1 (Value, thresholds and all periodic optimizers).** The lift has $V_3=V_2/2$ from every prescribed copy, and $V_3\ge z$ iff $V_2\ge2z$ for $z\in K$.
An eventually periodic lifted optimizer exists iff an eventually periodic base optimizer exists.
Every eventually periodic lifted optimizer has poison frequency zero, hence a poison-free tail projecting to an eventually periodic base word attaining $V_2$.
When at most two physical base matrices occur, exact coordinate output, closed $K$-threshold decisions and periodic-attainment decisions terminate by Continuation I, Theorem 65.1.

**Proof.** The base limit exists and is independent of the start by the primitive-connector argument; alternatively Theorem 116.1 applies directly.
Divide (121.3) by $t$ to get the value identity and the threshold equivalence.
More generally (121.7) shows that any infinite lifted word whose prefix rates tend to $V_3$ must have $p(t)/t\to0$, since $T-|q_{\min}|>0$.
For an eventually periodic edge word this excludes poison in its repeating tail, but permits finitely many prefix poisons.
Choose a boundary after that prefix. The alternating tail has an even physical period; reading its $b_e$ edges gives a legal eventually periodic base word.
Its initial active row is fixed and finite. Min-plus monotonicity and homogeneity bound its payoff difference from the base zero row uniformly by the sup norm of that initial row.
Equation (121.4) then identifies its limiting lifted rate with half its base rate, so that projection attains $V_2$.
Conversely lift an attaining base word, choosing the corresponding $a_e$ before each $b_e$; from $B_v$ omit the initial $a_e$.
Both constructions preserve eventual periodicity and halve the limiting rate.
Zero-density poison alone does not impose periodicity on an arbitrary nonperiodic word. $\square$

## 123. An observable third state at an odd horizon

**Proposition 123.1 (Exact $\sqrt2$ terminal separation).** Put $r=\sqrt2$, $c=1+r$, and take the one-vertex, two-loop base

$$
Q_+=\begin{pmatrix}3/2&3/2+c\\1/2+c&1/2\end{pmatrix},\qquad
Q_-=\begin{pmatrix}-r/2&c-r/2\\c+r/2&r/2\end{pmatrix}.
\tag{123.1}
$$

For $T=100$, deleting target state $2$ after the legal three-edge word $a_-b_-a_-$ raises its offline payoff by exactly $\sqrt2$.
The lifted value is $1-\sqrt2/2$, with no eventually periodic optimizer from either copy.

**Proof.** Direct recurrence gives $F_{D_-}F_C\mathbf0=(-r/2,r/2,100)$ and
$F_CF_{D_-}F_C\mathbf0=(r/2,100-r/2,-r/2)$.
The literal minimum is $-r/2$; the minimum over retained coordinates $0,1$ is $r/2$.
Thus the gap is exactly $r$, with the same prescribed Alice start and free Bob endpoints.
Continuation I, §63 proves that this base has value $2-r$ and no eventually periodic optimizer.
Corollary 122.1 transfers both assertions, including the exclusion of arbitrary eventually periodic lifted words containing poison. $\square$

## 124. Sources, attribution and finite verification

**Sources and scope.** Meyerovitch and Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, equation (6) and Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1), supplies the offline objective and primitive-graph conventions (`literature-attested`).
The block construction, asymptotic value transfer and odd-horizon example are credited to the completed colleague worker's `../q61/proof.txt` and `../q61/replay.py` (`repo-derived`).
The present writer adds the full finite-horizon theorem, both-copy proof, quantitative poison gap and explicit periodic-tail converse (`repo-derived`); no literature novelty claim is made.
Continuation I §§63–65 supplies the exact two-matrix base solver; §§66–68 concerns a broader three-state register construction, not an unrestricted field-membership solution.
The weighted synchronized quadratic-strip theorem and §§114–115 concern their respective physical subclasses; no common-switching-toll restriction is imposed on the base $Q_e$ here.
This is an exact block-lift subclass of complete three-state arbitrary-toll games, not an exact solver for all complete three-state inputs.
The original volume's Theorem 22.1 already answers the general exact-output part of Q6.1 negatively, even under a field-membership promise; universal $K$-membership remains a separate unresolved question, as in Remark 120.1.

**Provenance and checks.** Context: `consensus-rnd:sshx`, implementation stage, using the local Theory volume template.
The completed colleague supplied the construction; one Codex writer sequentially checked and strengthened it here. No independent review vote or reviewer identity is asserted.
The exact research replay checks both prescribed copies of a primitive two-vertex controller, every horizon through seven, the strict poison-loop bound and the $\sqrt2$ gap on two matrix fixtures. [Q6.1 research and formalization queue](https://github.com/the-omega-institute/trureturing-requests/issues/1255)
Short words are also checked by independent enumeration of all free-endpoint Bob walks; longer ones use the literal recurrence.
The local run passed 64 horizon maxima, 5,150 word checks (3,110 containing poison), and 166 independent Bob enumerations.
The finite replay corroborates the identities; the proofs establish the universal statements. Lean verification and Blueprint coverage are outstanding.

## 追加锚（本行以下为增补区）

## 125. Exact occupation values when every physical switch is expensive

This batch continues §124 of this volume at Theory revision `ce715f744f469326e01f7426e0b5ab824f28a81f`; its native-library reference is main revision `b7e2e8f22ff7b502289e8498361ce77b7ff98afd`. Sections 125–128 extend the supplied-structure exact classes, and §129 draws consequences of the original volume's existing Theorem 22.1. No earlier manuscript bytes or claims are changed. The objective remains Meyerovitch–Young's offline maximum over an entire Alice word, followed by the minimum over an entire Bob walk with both Bob endpoints free. Throughout, $K=\mathbb Q(\sqrt2)$ has its positive real embedding.

**Theorem 125.1 (Large-fee occupation LP, including the boundary).** Alice has one vertex with $m\ge1$ distinguished loops; Bob has $d\ge1$ vertices and every directed edge, including loops. Suppose the actual payoff matrices are

$$
P_a(i,j)=r_a+c_a(i,j)+q_j(a),\qquad
c_a(i,i)=0,\qquad c_a(i,j)\ge\kappa\quad(i\ne j),
\tag{125.1}
$$

with all displayed data in $K$. Define

$$
D_j=m\max_a|q_j(a)|+\sum_a|q_j(a)|,\qquad
D=\max_jD_j,\qquad
D_r=m\max_a|r_a|+\sum_a|r_a|.
\tag{125.2}
$$

If $\kappa\ge2D$, the original value is exactly

$$
L=\max_{p\in\Delta_m}\left(\sum_a p_ar_a+\min_j\sum_a p_aq_j(a)\right).
\tag{125.3}
$$

It belongs to $K$ and is computable by a finite LP over $K$. If $A_n=\max_{|w|=n}W(w)$, then

$$
nL-D_r-2D\le A_n\le nL\qquad(n\ge0).
\tag{125.4}
$$

An optimal infinite original Alice word is computable. If an optimal distribution $p$ is rational, one can choose this word periodic. Equality and both closed comparisons to every supplied $z\in K$ terminate. The off-diagonal fees may vary independently with the letter, source and destination.

*Proof.* Bob may stay at any fixed state $j$. For a word of empirical distribution $p$, this legal path gives

$$
W(w)\le |w|\left(\sum_a p_ar_a+\min_j\sum_a p_aq_j(a)\right)\le |w|L.
\tag{125.5}
$$

Introduce $z$ with $z\le\sum_a p_aq_j(a)$ for every $j$ and maximize $\sum_a p_ar_a+z$. Restricting $z$ between the smallest and largest of the finitely many $q_j(a)$ retains an optimum and makes a compact polytope over $K$. A maximizing vertex has coordinates in $K$, by exact linear algebra. Thus a maximizing $p\in K^m$ is computable without exchanging the two players' quantifiers.

For each $a$ with $p_a>0$, merge the event times $k/p_a$, $k=1,2,\ldots$, breaking equal times by a fixed order of the physical letters. Emit the corresponding letter. At the $n$th event time $t_n$, let $N_a(n)$ count its emitted occurrences. Partly processed ties are included in

$$
e_a(n)=p_at_n-N_a(n)\in[0,1],\qquad
t_n-n=\sum_a e_a(n)\in[0,m].
\tag{125.6}
$$

For $p_a=0$ set $e_a=0$, and at $n=0$ set $t_0=0$. A processed stream has count $\lfloor p_at_n\rfloor$; an unprocessed stream tied at that time has count $p_at_n-1$. These facts prove (125.6), also when several events coincide.

Put $\mu_j=\sum_a p_aq_j(a)$ and $S_j(n)=\sum_a N_a(n)q_j(a)$. Then

$$
S_j(n)-n\mu_j=(t_n-n)\mu_j-\sum_a e_a(n)q_j(a),\qquad
|S_j(n)-n\mu_j|\le D_j.
\tag{125.7}
$$

Subtracting two prefix estimates bounds the $q_j$-sum on every interval of length $\ell$ below by $\ell\mu_j-2D$. For any actual Bob walk, let $s$ count its off-diagonal transitions. Its destination-state sequence has at most $s+1$ constant intervals, including the possibility that its first transition switches. Summing their bounds and its actual fees gives

$$
\begin{aligned}
\operatorname{cost}(w,q)
&\ge\sum_{t=1}^n r_{a_t}+n\min_j\mu_j-2D(s+1)+\kappa s\\
&\ge\sum_{t=1}^n r_{a_t}+n\min_j\mu_j-2D.
\end{aligned}
\tag{125.8}
$$

This holds for every starting state, terminal state and complete Bob path against this single fixed Alice word, hence for their offline minimum. The same event-count calculation for $r_a$ bounds $|\sum_t r_{a_t}-n\sum_a p_ar_a|$ by $D_r$. This proves (125.4), the limit $V=L$, and attainment by this event word. Event order is decidable in $K$. If $Np_a$ are integers, translation of event time by $N$ repeats the same ordered list of $N$ events, including the tie rule; the emitted word is periodic. Exact field arithmetic and order decide the stated comparisons. $\square$

**Corollary 125.2 (A finite exact upper certificate).** The dual LP is

$$
\min\lambda,\qquad \alpha_j\ge0,\quad \sum_j\alpha_j=1,\qquad
\lambda\ge r_a+\sum_j\alpha_jq_j(a)\quad\text{for every }a.
\tag{125.9}
$$

Its optimum is $L$ and has a solution in $K$. Every feasible pair gives $W(w)\le |w|\lambda$ for every original word.

*Proof.* Finite LP duality gives equality of the optima and an optimal field-valued solution. Directly, the minimum of Bob's constant-state path costs is at most their $\alpha$-weighted average, which is at most $|w|\lambda$. The matching lower certificate is the event schedule and (125.8), rather than an assumed finite exact quotient of all projective rows. $\square$

## 126. A complete three-state class with five independent rewards and three probes

**Definition 126.1 (Physical matrices).** Put $\theta=\sqrt2-1$ and $\beta=1-\theta=2-\sqrt2$. The five move letters $I,X^+,X^-,Y^+,Y^-$ have destination shifts

$$
\begin{array}{c|ccccc}
a&I&X^+&X^-&Y^+&Y^-\\\hline
q(a)&(0,0,0)&(0,\theta,0)&(0,-\beta,0)&(0,0,\theta)&(0,0,-\beta).
\end{array}
\tag{126.1}
$$

For each letter independently choose all six off-diagonal fees $c_a(i,j)\in K\cap[10,15]$, with $c_a(i,i)=0$, and choose arbitrary common rewards $r_a\in K$. Define all nine physical entries by $M_a(i,j)=r_a+c_a(i,j)+q_j(a)$. Add three probe letters with rewards $u_i\in K$ satisfying $u_i\le r_I+15$ and matrices

$$
M_{p_i}(k,j)=
\begin{cases}u_i-32,&k=i,\\u_i+1,&k\ne i.\end{cases}
\tag{126.2}
$$

Alice has these eight distinct loops on one vertex. Bob is the complete three-state graph with loops. Both physical graphs are primitive. Starting from $A(\varepsilon)=(0,0,0)$, use

$$
F_a(A)_j=\min_i(A_i+M_a(i,j)),\qquad
A(wa)=F_a(A(w)),\qquad W(w)=\min_jA_j(w).
\tag{126.3}
$$

Splitting actual Bob paths at the last edge proves this recurrence, with both endpoints free.

**Lemma 126.2 (Probe domination at every horizon).** Every reachable row has spread less than $17$. On these rows,

$$
F_{p_i}(A)=(A_i-32+u_i)\mathbf1\le F_I(A)
\tag{126.4}
$$

coordinatewise. Consequently the eight-letter and five-move horizon maxima agree at every $n$.

*Proof.* For any move and any input row, the difference of two column minima is bounded by the largest rowwise difference of the corresponding entries. Here the fees lie in $[0,15]$ and each shift magnitude is less than one, so this bound is less than $17$. Common rewards cancel. A probe has identical columns. Every competing source $k\ne i$ for probe $p_i$ exceeds the designated source by $A_k-A_i+33>16$, proving its exact readout. Since

$$
A_i-32+u_i\le\min A+17-32+u_i\le\min A+r_I
\le F_I(A)_j,
\tag{126.5}
$$

the domination follows. Replacing a probe by the actual idle edge raises every endpoint score, and min-plus monotonicity propagates this through the common suffix. Repeating the replacement proves equality of the two horizon maxima. All intermediate words are legal and all Bob terminal states remain present. $\square$

For the five moves, $D_0=0$ and $D_1=D_2=5\beta+1<4$. Thus the sufficient switching threshold is less than $8$, whereas every physical fee is at least $10$. Theorem 125.1 applies with the uniform discrepancy bound $4$, independently of the five rewards. The fixed unequal matrix of Continuation I §66 is one specialization; independent per-letter fees are also allowed here.

## 127. Eight exact expressions and a complete test for periodic attainment

Write $(r_0,r_+,r_-,s_+,s_-)$ for the five move rewards. Define

$$
\begin{aligned}
L_0&=r_0,& L_{X+}&=r_+,&L_{X-}&=r_--\beta,\\
L_{Y+}&=s_+,&L_{Y-}&=s_--\beta,\\
L_{Xb}&=\beta r_++\theta r_-,&
L_{Yb}&=\beta s_++\theta s_-,&
L_{--}&=(r_-+s_--\beta)/2.
\end{aligned}
\tag{127.1}
$$

**Theorem 127.1 (All rewards, all ties).** For every game of Definition 126.1,

$$
V=\max(L_0,L_{X+},L_{X-},L_{Y+},L_{Y-},L_{Xb},L_{Yb},L_{--}).
\tag{127.2}
$$

An eventually periodic optimizer exists if and only if

$$
V=\max(L_0,L_{X+},L_{X-},L_{Y+},L_{Y-},L_{--}).
\tag{127.3}
$$

When it exists, a purely periodic move word of period at most two suffices. Exact output, equality, either closed threshold, and periodic attainment are finite exact tests, including all boundary ties.

*Proof.* The preceding sections reduce the value to the LP

$$
\max(p\cdot r+z),\qquad p\in\Delta_5,\qquad
z\le0,\quad z\le\mu_X:=\theta p_{X+}-\beta p_{X-},\quad
z\le\mu_Y:=\theta p_{Y+}-\beta p_{Y-}.
\tag{127.4}
$$

Partition the simplex according to which of $0,\mu_X,\mu_Y$ is least. The objective on each resulting polytope is affine. Its possible maximizing vertices are precisely the five pure distributions and

$$
(0,\beta,\theta,0,0),\qquad
(0,0,0,\beta,\theta),\qquad
(0,0,1/2,0,1/2).
\tag{127.5}
$$

To check completeness, a point supported on two letters can be a new vertex only at a least-drift equality. On edges between opposite signs in the same coordinate this gives its balanced pair. On the $X^-,Y^-$ edge it gives equal weights. A positive-coordinate letter paired with a letter of the other coordinate has no additional interior equality that is least; idle has zero shift and yields none. A vertex with at least three positive coordinates needs both independent equalities $\mu_X=\mu_Y=0$. With three supported letters, this is impossible: nonzero balanced mass in either coordinate needs both of its signs, and with only one coordinate present the second equality is identically zero on the support. With four or more supported letters the support face has dimension at least three, so two equalities cannot isolate a vertex. This gives the list. Their least drifts are respectively $0,0,-\beta,0,-\beta,0,0,-\beta/2$, proving (127.2).

The five pure distributions and the half-minus distribution are rational. Their periodic event words are the corresponding constant letter and the alternating $X^-,Y^-$ word. If any is optimal, Theorem 125.1 proves attainment.

Conversely an eventually periodic move word has a rational tail distribution $p$. The constant-state bound (125.5) bounds its asymptotic rate by the objective in (127.4) at $p$. A finite prefix does not affect this rate: if two finite input rows differ by at most $C$ in sup norm, monotonicity and additive homogeneity keep every later terminal minimum within $C$.

If (127.3) fails, the only optimal vertices are one or both balanced vertices in (127.5). A maximizer, on its affine partition piece, is a convex combination of its optimal vertices. Hence every optimal $p$ is a convex combination of those balanced pairs. At least one coordinate has nonzero mass and obeys

$$
p_{X-}/p_{X+}=\theta/\beta\notin\mathbb Q
\quad\text{or}\quad
p_{Y-}/p_{Y+}=\theta/\beta\notin\mathbb Q.
\tag{127.6}
$$

Such a distribution is not rational, excluding a periodic tail. Replacing all probes of an eventually periodic eight-letter optimizer by idle preserves eventual periodicity and can only improve its rate; the global bound $V$ then forces equality. Thus probes cannot evade the converse. $\square$

There are a constant number of field operations in these tests. In the usual rational-pair representation of $K$, exact zero tests and rational square comparisons decide order, so the bit complexity is polynomial in the supplied parameters. This is an algorithm for the displayed structural class; it does not recognize every possible reduction of an arbitrary input to that class.

## 128. Two physical dense registers, aperiodic equality, and dense optimal trajectories

**Proposition 128.1 (Exact accessibility and observation dimension).** For all the rewards and fees of Definition 126.1, at each length $2k$ there are $(k+1)^2$ actual prefixes with rows

$$
A(w_{k,a,b})=(R,R+\{a\theta\},R+\{b\theta\}),\qquad
0\le a,b\le k,
\tag{128.1}
$$

where $R$ is the sum of that word's common move rewards. Their projective union is dense in $[0,1]^2$, and their literal probe residuals are

$$
W(w_{k,a,b}p_i)-W(w_{k,a,b})=x_i-32+u_i,
\qquad(x_1,x_2)=(\{a\theta\},\{b\theta\}).
\tag{128.2}
$$

Exactly two real projective registers suffice and are necessary in the uniformly semialgebraic residual model of Continuation I, Theorem 66.3, with arbitrary finite control and the exact clock free. This assertion does not restrict arbitrary nonsemialgebraic encodings into one real.

*Proof.* Common rewards cancel projectively. From $(R,R+x,R+y)$ in the half-open square, choose $X^+$ if $x+\theta<1$, otherwise $X^-$. The proposed diagonal output rotates $x$ modulo one; use the analogous rule for $y$. Every proposed score lies in the same interval of length one, while all off-diagonal alternatives cost at least ten before their shift. Thus these are literal column minima for arbitrary admissible fees. Take $a$ such $X$ rotations, $k-a$ idle edges, $b$ $Y$ rotations and $k-b$ idles. This proves (128.1); $W(w)=R$ and (126.4) prove (128.2). Irrational rotation gives distinct $x_0,\ldots,x_k$ and density of their union; independent choices give the square.

For necessity, subtract the fixed constants $u_i-32$ from the two residual readouts. At time $2k$ their joint image must contain the Cartesian grid $S_k^2$, $|S_k|=k+1$. The proof of Theorem 66.3 gives a uniform degree $D$ such that the joint image of finitely many one-register uniformly semialgebraic readouts, at any fixed clock value, lies in the zero set of a nonzero polynomial of degree at most $D$. Such a zero set contains at most $D(k+1)$ points of $S_k^2$, whereas this grid has $(k+1)^2$. Large $k$ is a contradiction. For sufficiency, keep $z_i=A_i-A_0$ and $s=A_0$. With $v=(0,z_1,z_2)$ put $h_j=\min_i(v_i+M_a(i,j))$ and update $s'=s+h_0$, $z_i'=h_i-h_0$. Output $s+\min(0,z_1,z_2)$. These are fixed finite piecewise-affine maps on all words. $\square$

The four physical coordinate increments generate $\mathbb Z[\theta]^2$: the difference of the plus and minus increment in either coordinate is one, and its plus increment is $\theta$. Every nonzero $K$-linear form has a nonzero coefficient on some coordinate, so its image of this group contains a nonzero multiple of $\mathbb Z+\theta\mathbb Z$, which is dense in $\mathbb R$. This directly proves nondiscreteness of the group image; density of its rational span alone would not imply that conclusion.

For a concrete aperiodic optimizer, set $r_0=r_+=s_+=0$, $r_-=s_-=t\ge0$, and $u_i=0$. The full phase diagram is

$$
V=\max(\theta t,t-\beta/2).
\tag{128.3}
$$

For $0<t<1/2$, both balanced vertices are optimal and all six rational candidates are strictly smaller, so no eventually periodic optimizer exists. At $t=1/2$ the alternating minus word ties and becomes optimal; for $t>1/2$ it is optimal. At $t=1/4$ the exact value is $(\sqrt2-1)/4$, and the optimal distribution $(0,\beta/2,\theta/2,\beta/2,\theta/2)$ uses both physical coordinate pairs with positive frequency.

**Proposition 128.2 (An optimal word with the square in its recurrent projective closure).** Every game of Definition 126.1 has a computable optimal infinite word whose recurrent projective closure contains $[0,1]^2$. In particular, this is possible in the aperiodic regime above.

*Proof.* Enumerate all pairs $(a,b)\in\mathbb N^2$ without repetitions. Let $E_j$ be probe $p_0$, followed by the preparation in (128.1), choosing $k=\max(a,b)$. Its first edge resets the incoming row to a constant, so its final projective point is the prescribed pair, regardless of its earlier history. Let $e_j=|E_j|$.

Concatenate fresh prefixes $B_j$ of the optimal event word of Theorem 125.1, each followed by $E_j$. Choose their lengths $b_j$ effectively with

$$
b_j\ge j^2\left(j+1+\sum_{i=1}^{j+1}e_i\right).
\tag{128.4}
$$

The number of event blocks, the total excursion length, and the length of the current excursion, divided by the elapsed time, all tend to zero. For times within an event block this follows from the preceding block bound; for times within $E_j$ it follows from $b_j$ and the one-step lookahead in $b_{j-1}$. Thus the assertion holds at all prefixes, rather than only excursion endpoints.

For free-endpoint Bob minima, splitting any path gives $W(uv)\ge W(u)+W(v)$. Every event-block prefix of length $n$ has payoff at least $nV-C$ for one constant $C$, by (125.4). Every excursion prefix has payoff at least its length times the least physical edge cost. Superadditivity and the vanishing proportions therefore give $W(w_{[1,n]})\ge nV-o(n)$. The universal upper bound $A_n\le nV$ follows from (125.5) and probe domination. Hence this single word attains $V$ at every asymptotic horizon. Every relatively open rectangle in the square contains infinitely many of the enumerated phase pairs, by irrational rotation density, so the recurrent closure contains the full closed square. This is an existence assertion; it does not say that every optimal word has this closure. $\square$

## 129. Nonrecursive precision, output-size, period, and zero-certificate barriers

The input to this section is the original volume's **pre-existing Theorem 22.1**, at the pinned Theory revision. Its computable reduction from deterministic two-counter-machine halting produces primitive Alice graphs, complete nine-state Bob with loops, and a single fixed finite payoff alphabet in $K$. On this reduction image $V\in K$, $V=0$ for nonhalting and $V>0$ for halting. In the positive case the proof attains the value by a repeated legal segment, allowing a finite access prefix for a prescribed start. Positivity is r.e.-complete and zero equality is co-r.e.-complete. These are credited repository theorem inputs here, not deductions from the dense three-state example.

**Corollary 129.1 (Four absence-of-computable-bound consequences).** For the fixed-alphabet reduction image just specified, with input description length $s$ in a fixed effective finite encoding, there is no:

1. Total computable $B(s)$ such that every positive value of an input of length at most $s$ satisfies $V\ge2^{-B(s)}$.
2. Total computable bound in $s$ on the coefficient bit length of the unique exact representation $V=a+b\sqrt2$, $a,b\in\mathbb Q$, using reduced rational coefficients.
3. Total computable bound in $s$ on the shortest period of a positive-rate legal eventually periodic Alice word on positive instances, even though each positive instance has an optimal periodic tail.
4. Sound and complete recursively enumerable finite certificate system for $V=0$ with computable verification on this promise family.

*Proof.* For (1), suppose such $B$ exists and put $\delta=2^{-B(s)}$. Theorem 116.1 computes an interval $[\ell,\ell+h]$ containing $V$, with $0<h<\delta/3$. If $V=0$, its upper endpoint is at most $h$; if $V>0$, its upper endpoint is at least $\delta$. Comparing it to $\delta/2$ decides halting. The accuracy algorithm may be very expensive, but it terminates, which suffices for the contradiction.

For (2), a computable coefficient-size bound yields a computably enumerable finite list of all possible coefficient pairs up to that size. Exact field comparisons find its least positive absolute represented value, and a sufficiently small positive dyadic lower bound for that number gives the forbidden bound in (1). Zero pairs are discarded. For each fixed size there really are only finitely many inputs and a positive minimum over their positive values when that set is nonempty; the obstruction is to computing a uniform bound.

For (3), enumerate all positive-length legal closed Alice words up to the proposed period bound. For each period $u$, form its original min-plus product $M_u$. Every entry is finite because Bob is complete. The exact rate of its repetition is

$$
\rho(u)=\frac{1}{|u|}\min_C\frac{\operatorname{weight}_{M_u}(C)}{|C|},
\tag{129.1}
$$

where $C$ ranges over the finitely many simple directed cycles, including loops, of the period matrix graph. Cycle deletion gives the lower bound up to a bounded simple-path remainder; following a minimum-mean cycle gives the reverse bound, with bounded unfinished-period error. All rates are in $K$. Finite access prefixes do not affect rates by sup-norm input-row comparison, and primitive Alice makes the required period reachable from a prescribed start. A positive hard instance has such a positive-rate period by Theorem 22.1. A zero instance cannot have one, since its repetition would force $V>0$. The finite search would decide halting, a contradiction. This rules out a bound on a positive witness period, hence also a bound on an optimal witness period.

For (4), enumerate the proposed certificates and run their verifier. Completeness semidecides zero equality, hence nonhalting, on the reduction image. Halting is already semidecidable; dovetailing the two procedures would decide it. The same argument applies if verification is merely semidecidable, by dovetailing verifications. In particular there cannot always be a finite exact upper Bellman certificate at rate zero with computable verification on this family: there $V\le0$ is equivalent to $V=0$. $\square$

For $d=9$ the accuracy graph of Theorem 116.1 still has an explicit bound polynomial in $1/h$ at fixed spread. Corollary 129.1 shows that this does not supply a computable input-size precision cutoff for all zero cases. Likewise, field membership on this promise family does not imply a recursive output-size or period bound.

The comparator direction matters. This reduction has $V\ge0$ on every output, so it proves hardness of $V=0$ and $V\le0$, not undecidability of $V\ge0$. Negating all payoffs does not generally negate an offline max-min value. For lower closed thresholds, Continuation I, Corollary 62.2 already proves PSPACE completeness for binary integer payoffs and complete Bob; that is a credited lower bound for the unrestricted $K$ problem. No general lower-closed-threshold undecidability theorem is asserted here.

## 130. Literature, predecessor results, and the exact scope of the additions

**Sources and attribution.** Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1](https://arxiv.org/abs/2603.21449v1), give the graph conventions, the original offline objective in [equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6), the integer-payoff Theorem C, and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). The two parts of that question concern terminating exact output and universal field membership. Integer-payoff results are not extended to irrational payoffs by rational scaling. These source identifications are `literature-attested`; the new structural formulas are not attributed to that paper.

Finite LP duality and vertex solutions over an ordered subfield are standard linear programming facts; see Alexander Schrijver, *Theory of Linear and Integer Programming*, Wiley, 1986. The periodic min-plus rate calculation is the standard minimum-cycle-mean principle; see Richard M. Karp, [*A characterization of the minimum cycle mean in a digraph*](https://doi.org/10.1016/0012-365X(78)90011-0), *Discrete Mathematics* 23 (1978), 309–311. Equation (129.1) also has the direct cycle-deletion proof above. Irrational rotation density is classical, and the event-time bounded-discrepancy scheduler is explicitly reused from the repository; none of these ingredients is claimed as new.

Andrej Dudenhefner, [*Certified Decision Procedures for Two-Counter Machines*](https://doi.org/10.4230/LIPIcs.FSCD.2022.16), FSCD 2022, supplies the CM2 semantics and undecidability used by the repository's Theorem 22.1. The specific primitive-game compiler, fixed alphabet, nine Bob states, field-membership promise and periodic positive case are from **that repository theorem**, not from Dudenhefner. Corollary 129.1 derives new stopping and representation consequences from this credited theorem together with this volume's finite-precision theorem. It is not a new proof or formal verification of the compiler.

**Repository predecessors.** Continuation I §§66–68 already contains the zero-reward three-state physical matrices, dense same-time grids, two-register observation lower bound, fixed word-threshold obstructions, and zero-reward maximizing frequency polytope. The scheduler already appears in [*Closed skew phase control*, Proposition 5.1](MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md#5-rank-four-equality-and-the-six-step-obstruction), where it is also proved insufficient for every guarded skew trajectory. Sections 125–128 use it only in a freely chosen letter schedule, with the displayed fee estimate controlling all actual Bob switches. The scheduler does not solve arbitrary guarded controllers.

The existing frequency polytope of §68 concerns zero-reward ground states. It alone does not optimize five arbitrary common rewards: negative-drift pure and half-minus candidates in (127.1) are then necessary. Sections 121–124 transfer solved two-state values through a block lift; they do not give the eight-expression formula for independently rewarded five-move matrices. Sections 116–120 provide general finite precision and finite approximate upper certificates; the exact matching estimate (125.8) supplies the extra stopping argument for the present class.

The pinned main sources `Q61ExactMarkedTwoState.lean`, `Q61ClosedCircleTransfer.lean`, `Q61CompactAssignmentSlack.lean`, `Q61ApproximateReturnStability.lean`, and `MeyerovitchYoungQ61DFAIntersection.lean`, under `D5/S3/Combinatorics/Graph/Walks/`, were consulted for their existing exact recurrence, transfer, stability and special-class results. Reading them is not a Lean proof of Theorem 125.1, Theorem 127.1 or Corollary 129.1. In particular, the existing raw-score stability and append inequalities agree with the elementary arguments used here; no new compiled application is claimed.

**Contribution status.** The large-fee occupation theorem, all-reward eight-term evaluation, exact periodic-attainment criterion, and precision-barrier consequences are developed in the supplied research note `crossdomain-dec06-round5/q61/proof.txt` and audited here (`repo-derived`). This writer makes the group-image argument direct, gives an explicit all-prefix dense-excursion schedule, and spells out the affine-piece and comparator boundaries. The two-register necessity argument reuses Theorem 66.3 with the new residual constants removed; the old fixed word-threshold obstruction is credited at its original zero-reward specialization, not asserted for every new reward choice. No exhaustive literature novelty claim is made.

The class here has complete physical three-state Bob matrices, two accessible observable dense projective coordinates, and exact equality even when optimal schedules are aperiodic. This is neither an unrestricted complete-three-state equality solver nor a proof that all primitive $K$-payoff values lie in $K$. Those broader questions, a general lower-closed-threshold undecidability result, and Lean/kernel verification of these additions remain outside the established results.

## 131. Independent audit and native finite evidence

**Audit provenance.** Context: `consensus-rnd:sshx`, implementation stage, 6 December 2026. A completed colleague's `../q61/proof.txt` is the mathematical source; this writer independently read the proofs, the exact pinned Theory blobs, the relevant exact pinned main sources, and Meyerovitch–Young v1. No additional worker, oracle, review vote or external dispatch was used. The mathematical audit accepts the claims with the clarifications and direct proofs supplied in §§127–130. The coefficient-group shortcut in the source note is not used as a proof. The CM2-to-game reduction remains an explicitly inherited repository theorem input.

The independent checker `crossdomain-dec06-round5/q61-delivery/audit.py` uses exact rational pairs for $K$ and integer/rational square comparisons, without floating point, solver packages or build tools. It eliminates the idle variable before independently enumerating LP active sets; checks the complete eight-vertex list and arbitrary independent reward fixtures; computes actual periodic rates by min-plus period products and simple-cycle enumeration; and compares the literal recurrence to exhaustive enumeration of all Bob paths on eight-letter words through length three. It also checks extremal allowed probe rewards, coordinatewise idle domination, complete probe replacement, and the physical same-time grids with rewards and per-letter unequal fees.

Separate fixtures test Theorem 125.1 at the inclusive boundary $\kappa=2D$, with two Bob states, nonzero rewards, positive and negative destination shifts, rational and irrational event frequencies, partly processed event ties, zero-frequency letters, interval discrepancies, and exhaustive short Bob paths. The example's periods through length three have strictly smaller rate than $\theta/4$, while its boundary $t=1/2$ has the asserted optimal period two. These finite checks corroborate the proofs; short-period enumeration does not prove the infinite nonattainment assertion, and no finite enumeration verifies the undecidability theorem.

`verification.json` records exact source and append fingerprints, check counts and actual observed checkout heads. The immutable source objects are Theory `ce715f744f469326e01f7426e0b5ab824f28a81f` and main `b7e2e8f22ff7b502289e8498361ce77b7ff98afd`, even if a shared checkout head moves. The independently retrieved primary HTML has 676,204 bytes and SHA-256 `584c699f38874f3bb2ee38ae7ee13a51c831685f994fbf3894b3280362f28543`. `native-terminal-result.txt` retains native stdout/stderr and `native-terminal.json` the actual process exit status. The delivered `append.txt` begins at §125, numbers every new section consecutively through §131, and ends with the exact appendix anchor below. All repository access for this delivery was read-only. No build, worktree, Git write, ingestion or publication was performed.

## 追加锚（本行以下为增补区）

## 132. Exact event-phase compensation with signed physical switching costs

Use the actual Meyerovitch–Young finite primitive graph, offline
min-over-legal-walks objective and ordered field
$K=\mathbb Q(\sqrt2)$ of arXiv:2603.21449v1, §2.2 and Question 6.1,
and the pinned Theory d7a48df80784cf71d816318ab25a4ad7bf816ed2
MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_II,
especially §§125–131. We develop a recognizable class of genuine
min-plus payoff matrices on complete Bob graphs with a fixed start
and free terminal. The Pro broker produced the directed-cycle
extension of the previous uniform toll hypothesis. The construction below is a stronger
schedule-dependent refinement.

Alice has one vertex and finitely many distinct loops $a$ in
an alphabet $\mathcal A$. Bob has $d$ vertices and all directed
edges, including loops. Both graphs are primitive. Payoffs of
the actual edge pair are arbitrary field elements $P_a(i,j)$.
For each input define $r_a,q_j(a),c_a(i,j)\in K$ with

$$
P_a(i,j)=r_a+q_j(a)+c_a(i,j),\qquad c_a(i,i)=0 .
$$

One can always take $r_a=0$, $q_j(a)=P_a(j,j)$ and define
$c_a(i,j)$ by difference. In particular the off-diagonal
$c_a(i,j)$ are allowed to be signed. Any required nonnegative
payoff convention can be met by adding a sufficiently large
common field constant to every payoff; this shifts every
finite-horizon average and the value by that constant.

Set

$$
L=\max_{p\in\Delta_{\mathcal A}}
\left(\sum_a p_ar_a+\min_j \mu_j(p)\right),
\qquad \mu_j(p)=\sum_a p_aq_j(a).
$$

This is a finite LP with optimum and an optimizing vector in
$K$. For any word of length $n$ its empirical distribution $p$
makes the staying path in state $j$ have cost
$n(\sum_a p_a r_a+\mu_j(p))$, up to its single first
transition from the prescribed Bob start to $j$ in the
complete graph. Consequently $W_n(w)\le nL+C_*$ for a fixed
constant $C_*=\max_{a,i,j}|c_a(i,j)|$, for every word.
This bound uses exactly its empirical distribution and requires
no discrepancy approximation.

Choose any optimizing $p\in K^{\mathcal A}$ and a total order on
the letters with $p_a>0$. The event word lists all events
$(a,k)$ with $k\in\mathbb N_{>0}$ in increasing order of
$k/p_a$, breaking ties by that total order. Let $N_b(n)$ be
the prefix count and put

$$
E_j(n)=\sum_b(q_j(b)-\mu_j(p))\,N_b(n),\qquad E_j(0)=0 .
$$

For the next event $(a,k)$ at time $t=k/p_a$, put
$u_b(a,k)=p_bt-N_b(n)$ for all active $b$, and $u_b=0$ for
inactive letters. The exact earlier-event count gives

$$
u_b(a,k)=
\begin{cases}
\{k p_b/p_a\},&kp_b/p_a\notin\mathbb Z,\\
0,&kp_b/p_a\in\mathbb Z,\ b<a\text{ in the tie order},\\
1,&kp_b/p_a\in\mathbb Z,\ b\ge a\text{ in the tie order}.
\end{cases}
$$

Thus $0\le u_b\le1$ and $u_a=1$. Centering in the definition
of $E_j$ cancels the event time, giving the exact identity

$$
E_j(n)=-\sum_b(q_j(b)-\mu_j(p))u_b(a,k).
\tag{1}
$$

In particular $E_j(n)$ is uniformly bounded, as is the analogous
centered discrepancy $E_r(n)$ for the scalar reward $r$.

For each actual off-diagonal transition and active letter set

$$
\begin{aligned}
d_{ij,b}&=q_i(b)-q_j(b)-(\mu_i(p)-\mu_j(p)),\\
L_{ij,a}(p)&=\sup_{k\ge1}\sum_{b:p_b>0}d_{ij,b}u_b(a,k),\\
b_p(i,j)&=\min_{a:p_a>0}\bigl(c_a(i,j)-L_{ij,a}(p)\bigr).
\end{aligned}
\tag{2}
$$

The letter-indexed supremum depends on the actual event schedule
including the tie order.

**Theorem 132.1 (Exact finite computation of the phase compensation).**
All $L_{ij,a}(p)$ belong to $K$ and are computable by finitely
many exact field operations and comparisons.

Proof. Fix active $a$ and write every ratio
$r_b=p_b/p_a=\alpha_b+\beta_b\sqrt2$, $\alpha_b,\beta_b\in\mathbb Q$.
Choose a common positive integer $D$ clearing the denominators
of every $\alpha_b,\beta_b$. Partition $k=Dn+r$ with
$r\in\{0,\ldots,D-1\}$ and $k\ge1$. Set $B_b=D\beta_b\in\mathbb Z$.
If $\beta_b=0$, the fractional part and possible integer tie
are fixed by $r$ and the stipulated letter order. If $\beta_b\ne0$,
the actual ratio $kr_b$ is irrational for every positive integer
$k$. Its phase is exactly

$$
\{k r_b\}=\{r r_b+B_b\theta_n\},\qquad
\theta_n=\{n\sqrt2\}.
$$

The sequence $\theta_n$ for the admissible nonnegative integers
$n$ is dense on the unit circle (a finite number of exclusions
does not affect density). The finitely many affine functions
$\theta\mapsto r r_b+B_b\theta$ for irrational ratios have only
finitely many integer crossings on $[0,1]$, all with coordinates
in $K$. Between consecutive crossings, all the fractional
parts are affine continuous functions of $\theta$.
For actual admissible $n$ no irrational ratio crosses exactly
an integer, by the preceding irrationality argument. Therefore
the supremum of the linear functional in (2), on this residue
class, is the maximum of its one-sided endpoint values on the
finitely many open phase intervals, including each side of an
interior crossing and the inward sides of $0$ and $1$. Density makes each endpoint
value a limit along actual indices. The rational ratios and
their ties remain constant on the residue class.

For each affine piece, its endpoints and one-sided values
are obtained with exact ordered-field arithmetic. Enumerate
the finitely many residues and maximize these values. This
computes the exact supremum, including possible unattained
phase endpoints, and proves the theorem.

## 133. Exact occupation value under the phase-adjusted cycle certificate

The literal original paper's equations (6)–(7) leave Bob's initial
vertex free. The fixed-start and free-start minima for each
physical Alice word satisfy

$$
0\le W_n^{\rm fix}(w)-W_n^{\rm free}(w)
  \le \max_{a,i,i',j}|P_a(i,j)-P_a(i',j)|
$$

for $n\ge1$. The first inequality follows from containment of
path classes. For the second take an attaining free-start path
and replace its first edge by one from the prescribed start
to the same first destination. Completeness makes this edge
legal and bounds the cost difference. Both have the same
asymptotic value, including signed payoffs and a free terminal.

**Theorem 133.1 (Exact same physical occupation optimum).** Suppose
the directed graph weights $b_p(i,j)$ of (2) have no negative
directed cycle, for at least one LP optimum $p$ and selected
tie order. Then

$$
V=L\in K
$$

in the actual fixed-start, free-terminal game. The event word for that $p$ has $W_n=nV+O(1)$, uniformly in $n$. Equality
and both closed comparisons with any supplied threshold in $K$
are decidable on this certified class. A finite exact witness
consists of an optimal LP pair, the phase computations of
Theorem 132.1, and a no-negative-cycle potential on the Bob graph.

Proof. No negative cycle is equivalent to the existence of
field potentials $h_i$ with

$$
b_p(i,j)\ge h_j-h_i.
$$

This follows from shortest-path difference constraints over
the ordered field. In particular at every event $a_t$ and
every off-diagonal transition $(i,j)$, (1)–(2) give

$$
c_{a_t}(i,j)+E_i(t-1)-E_j(t-1)
\ge h_j-h_i .
$$

Here $t$ in $a_t,E_j(t)$ denotes the integer event index.
For any actual Bob path $i_0=i_*,i_1,\ldots,i_n$, the exact
telescoping sum is

$$
\begin{aligned}
\sum_{t=1}^n(q_{i_t}(a_t)-\mu_{i_t})
&=\sum_{t=1}^n(E_{i_t}(t)-E_{i_t}(t-1))\\
&=E_{i_n}(n)+\sum_{t=1}^n
       (E_{i_{t-1}}(t-1)-E_{i_t}(t-1)).
\end{aligned}
$$

The initial term is zero. Diagonal transitions contribute
zero to the sum on the second line, and also have zero $c$.
Combining with the actual switching costs and the reward
discrepancy yields the simultaneous pathwise lower bound

$$
\operatorname{cost}\ge
n\left(\sum_a p_ar_a+\min_j\mu_j(p)\right)
-\|E_r\|_\infty-\max_j\|E_j\|_\infty-\operatorname{osc}(h).
$$

This applies to every legal offline path at each finite prefix
and uses its actual costs, including signed costs. Taking the
minimum and the universal empirical LP upper proves the exact
value and attainment. The LP, phase computation and shortest
paths use only finite operations in $K$. To obtain an algorithm
for the directly recognizable vertex-certified subclass, enumerate the finitely
many LP vertices attaining $L$ and all total tie orders on
their supports, and check (2) via Theorem 132.1. Every accepted
certificate gives the exact value and both closed threshold
comparisons. The mathematical sufficient condition also applies to other optimizing
vectors supplied with a certificate. Vertex enumeration need not find a
certificate lying in the interior of an optimal face.

The earlier uniform condition $c_a(i,j)\ge2D_0$ from §125,
or the potential-corrected directed-cycle condition from Pro,
implies a sufficient condition here whenever its discrepancy
bound controls all $E_i-E_j$. The phase formula uses the
particular letter and attainable event arithmetic, and can
cover matrices with no static nonnegative-toll gauge.

## 134. Signed physical example with no periodic attainment

**Theorem 134.1.**
There is a complete five-state Bob (all loops), three-loop
Alice, and a payoff alphabet in $K$ with the conclusion of
Theorem 133.1 such that the graph of minimum raw off-diagonal
$c_a(i,j)$ has a strictly negative cycle. Hence no static
potential makes all the original tolls nonnegative.

Proof. Use letters $A,B,C$ ordered $A<B<C$. Let $\alpha=\sqrt2$
and use the five destination rows, with $r_a=0$,

$$
q_0=(0,0,0),\quad
q_1=(-1,3,0),\quad q_2=-q_1,\quad
q_3=(0,-\alpha,1),\quad q_4=-q_3 .
$$

Set every diagonal $c_a(i,i)=0$ and all off-diagonal entries
equal to $10$ except

$$
c_B(0,1)=-3,\qquad c_A(1,0)=2 .
$$

The maximum minimum LP value is zero, which is attained if
and only if both $-p_A+3p_B=0$ and $-\alpha p_B+p_C=0$.
Its unique optimizer is

$$
p_A=\frac3{4+\alpha},\quad
p_B=\frac1{4+\alpha},\quad
p_C=\frac{\alpha}{4+\alpha}.
$$

All destination means are zero. The raw cycle using switch
$0\to1$ on $B$ and $1\to0$ on $A$ has cost $-3+2=-1$.
Thus the minimum raw toll graph has a negative cycle.

Nevertheless on the actual optimal event word
$E_0(n)-E_1(n)=N_A(n)-3N_B(n)$. Just before a $B$ event
of number $k$, the $A$ event numbered $3k$ has already
been processed by the tie order. Hence $N_A=3k$ and
$N_B=k-1$, so that $E_0-E_1=3$. The adjusted cost of
$0\to1$ on $B$ is zero. Just before an $A$ event of
number $k$, the value $N_A-3N_B$ is in $\{0,1,2\}$:
if $k$ is a multiple of three, the tied $B$ is later,
giving two; otherwise it is the corresponding remainder
of $k-1$. Consequently the adjusted cost of $1\to0$
on $A$ is $2-(N_A-3N_B)\ge0$.
Interspersing $C$ events does not affect either of these
two counts. All other adjusted off-diagonal costs are
nonnegative, since (1) gives
$|E_i(n)|\le\sum_b|q_i(b)|\le4$ for all states.
Theorem 133.1 therefore applies with $h_i=0$.

The physical optimal value is zero, every eventual periodic
Alice word has rational limiting letter frequencies, and the
empirical-loop upper gives its limiting payoff at most
$\min_j\mu_j(p)<0$. Strictness follows from uniqueness of
the irrational optimizing vector. Thus this actual primitive
game has one computable aperiodic optimal word and no
eventually periodic optimal word. Adding a common constant
to all payoffs preserves the negative adjusted toll cycle
and shifts the value and these strict comparisons.

This signed class uses genuine min-plus matrices without
assuming the original fees are nonnegative. The exact
phase algorithm is specific to the quadratic field, where
every ratio is rational-affine in one irrational generator.
The class, including its explicit graph, solves the original
offline fixed-start/free-terminal value for those cases.
The general Q6.1 field-membership question and arbitrary
reachable projective dynamics remain outstanding. The
pre-existing CM2 reduction and prior uniform toll theorem
remain separately attributed.

## 135. Actual non-discrete projective rows

**Corollary 135.1.** In the example of Theorem 134.1 take the prescribed
Bob start to be state zero. For the same computable optimal
event word, the actual reachable min-plus rows have a
non-discrete joint limit set in their state-three and state-four
coordinates relative to state zero.

Indeed, let $A_j(n)$ be the exact minimum cost of a Bob path
from zero ending at $j$ at prefix length $n$. All destination
means vanish. Define $F_j(n)=A_j(n)-E_j(n)$, with $+\infty$
for states unreachable at the initial empty prefix. The
literal min-plus recurrence is

$$
F_j(n)=\min_i\bigl[
 F_i(n-1)+c_{a_n}(i,j)+E_i(n-1)-E_j(n-1)
\bigr].
$$

Every adjusted entry is nonnegative by Theorem 134.1 and every
diagonal entry is zero. Thus $F_0(n)=0$, and every $F_j$
is nonnegative and nonincreasing after the first event,
when all states are reachable in the actual complete graph.
It follows that $F_j(n)$ has a finite limit $\ell_j$.

Immediately after the $k$-th $B$ event, the event time is
$k/p_B$. The $A$ event numbered $3k$ has been processed,
the $B$ count is $k$, and the $C$ count equals
$\lfloor\alpha k\rfloor$ since $\alpha=\sqrt2$ is irrational.
Therefore $E_3(n)=-\{\alpha k\}$ and
$E_4(n)=\{\alpha k\}$. The actual state-zero row value is
$A_0(n)=0$. Both projective coordinates therefore have the
joint subsequential limits

$$
(\ell_3-x,\ell_4+x),\qquad 0\le x\le1 ,
$$

by density of the irrational rotation and $F_j(n)\to\ell_j$.
Every point on this segment is a limit of the actual
fixed-start min-plus rows of the single optimal word.
This supplies two non-discrete physical projective coordinates
despite the absence of a static nonnegative-toll potential.

## 136. Original source, proof provenance, and exact replay

The primary source is Tom Meyerovitch and Aidan Young,
*Rationality and computability of the covering radius for sofic
shifts*, arXiv:2603.21449v1 (22 March 2026). The current official
abstract page was read again on 6 December 2026, SHA256
4753489d53fa53d2f6601953cfefb02fa36b1b4128b0d158017da7763b400fe0. Sections 2.2 and 4 give the primitive graph and
original free-endpoint offline objective. Question 6.1 is in §6.
The fixed-start comparison in §133 explicitly relates it to that
objective on complete Bob graphs.

The independent Pro task 32a86960-228c-49c4-a1f1-3acf6145265d supplied the
directed-cycle compensated sufficient condition. The new
author proof is ../q61/proof.txt, SHA256
1da55431b55bdbef4298bcee3d276ea5fbd583a37cc71de67b478f1a6fd035b0.
The independent subsequent Pro task a510bd1a-849a-4716-87ee-b443e6bc8fc4
verified the exact rational and irrational phase computation,
signed graph compensation, unique optimizer and actual projective
row limit. Both recorded observed-model gpt_6_pro, effort pro,
and terminal stop. The second reviewed input (before the
fixed/free start lemma and scope clarifications) has SHA256
a52967c6272b14bc16542be3c58633f39e6ef2ee17f8fc269f690bf22d0fa29f. The requested endpoint and
recognition qualifications and the fixed/free lemma have
been incorporated above.

The exact native replay uses the existing quadratic-field
arithmetic from the independent audit of §§125–131 and checks
600 literal fixed-start min-plus updates, including the raw
negative cycle, all adjusted nonnegative transition costs,
and 111 actual B-event phases in the signed physical example.
The later checker also includes the return-walk extension
separately. Finite replay corroborates the algebra and physical
recurrence; the analytic proof establishes the infinite
quantifiers.

The general quadratic-field membership and full arbitrary
primitive graph problem remain open within this theorem's
scope. The previously credited independent CM2 reduction is
unchanged. The results are independently reviewed mathematical
proofs awaiting Lean kernel formalization.

## 追加锚（本行以下为增补区）

## 137. Physical return-walk extension to multivertex Alice graphs

The event-phase theorem in §§132–136 applies with any finite alphabet
of real payoff matrices over $K=\mathbb Q(\sqrt2)$ and complete Bob
graph. The following extension uses the actual edge-pair payoffs and
the physical duration of Alice walks.

Fix a finite primitive Alice graph $G_A$, a complete finite Bob graph
with loops, arbitrary field edge-pair payoffs, a prescribed Bob start
and a prescribed Alice start vertex $v_0$. Use the free terminal convention for both paths. A free initial
Alice vertex is included in the uniform upper bounds and contains the
constructed fixed-start word. The comparison in §133 also applies to
all actual edge matrices, so fixing Bob's start has bounded cost. A finite Alice walk $w$ determines the
actual min-plus matrix $P_w$, with entry $(i,j)$ equal to the minimum
cost over all legal Bob paths of the same length from $i$ to $j$.
Every entry is finite because Bob's graph is complete. The exact
decomposition law is

$$
P_{uv}=P_u\otimes_{\min,+}P_v,\qquad
(P_u\otimes_{\min,+}P_v)(i,j)=\min_k(P_u(i,k)+P_v(k,j)).
$$

This follows by splitting every physical Bob path at the concatenation
boundary, and concatenating attaining finite paths. The product
therefore includes all actual internal Bob switches.

Select a reachable hub vertex $v$ in Alice's graph and a finite
nonempty menu of nonempty legal return walks $w_a:v\to v$.
Let $\ell_a=|w_a|>0$ be the physical length and $M_a=P_{w_a}$ the
actual min-plus product. Use any decomposition
$M_a(i,j)=r_a+q_j(a)+c_a(i,j)$ with $c_a(i,i)=0$.
The block-duration occupation LP is

$$
\begin{aligned}
L_{\rm ret}=\max_{x,z}\quad &\sum_a r_ax_a+z\\
x_a&\ge0,\qquad \sum_a\ell_a x_a=1,\\
z&\le\sum_a q_j(a)x_a\qquad\text{for every }j .
\end{aligned}
$$

Its optimum is attained in $K$. For nonzero $x$ satisfying the
normalization, put $p_a=x_a/\sum_bx_b$,
$d(p)=\sum_a p_a\ell_a$ and $\mu_j(p)=\sum_a p_a q_j(a)$.
The objective at maximal $z$ is exactly

$$
L(p)=\frac{\sum_a p_ar_a+\min_j\mu_j(p)}{d(p)}.
$$

This is the block occupation formula with actual integer durations.
It need not coincide with the occupation formula treating all
returns as equal length.

**Theorem 137.1 (Real duration and arbitrary internal Bob choices).**
Suppose an optimal $x$ of the return LP gives a frequency $p$ for
which the exact phase-adjusted weights $b_p(i,j)$ in (2) of §132 are
cycle-nonnegative, computed from the actual matrices $M_a$.
Then the infinite legal Alice path obtained by following a fixed
access walk $v_0\to v$ and concatenating the $p$-event schedule of
the actual return walks has asymptotic value $L_{\rm ret}$ at every
physical prefix. Among legal words that consist of these returns
after the fixed access, no asymptotic value exceeds $L_{\rm ret}$.

Proof. By the exact block min-plus concatenation identity the off-line
physical Bob optimum at every full return boundary is exactly the
one for the event sequence of matrices $M_a$, given the initial
Bob row. The proof of Theorem 133.1 gives a linear
lower bound in the block count $m$: for every Bob path,

$$
\operatorname{cost}\ge
m\left(\sum_a p_ar_a+\min_j\mu_j(p)\right)-C
$$

with a constant independent of $m$ and of the endpoint. It is uniform
over the starting Bob vertex, since only the bounded oscillation
of the difference-constraint potential enters. The fixed access
walk changes this constant by at most its length times the greatest
absolute edge payoff. The event counts satisfy uniform discrepancy,
so the physical elapsed length is
$\sum_a\ell_aN_a(m)=m d(p)+O(1)$. Thus the lower rate at return
boundaries is $L_{\rm ret}$.

Conversely for any sequence of full returns, Bob can move to a fixed
boundary state $j$ in the first block and then follow an attaining
internal path from $j$ to $j$ in each subsequent block.
The first block costs a uniformly bounded correction since the menu
is finite. The empirical counts of complete returns divided by
their actual total length satisfy the return LP normalization.
Thus the total minimum cost is at most the total length times
$L_{\rm ret}$ plus a constant. A partial final block has length at
most $\ell_{\max}$, so its additional cost lies between
$-\ell_{\max}C_0$ and $\ell_{\max}C_0$ for the maximum absolute
physical edge payoff $C_0$. These two bounds hold for every
partial prefix, by restricting or extending a legal Bob path.
They preserve both asymptotic bounds at all physical horizons.

## 138. Matching a full primitive Alice graph

**Theorem 138.1.** Define the
global edge occupation LP using one variable $f_e$ per actual
directed Alice edge, including parallel edges:

$$
\begin{aligned}
L_{\rm edge}=\max_{f,z}\quad &z\\
f_e&\ge0,\qquad \sum_e f_e=1,\\
\sum_{e:\operatorname{out}(e)=u}f_e
 &=\sum_{e:\operatorname{in}(e)=u}f_e
 \quad\text{for each Alice vertex }u,\\
z&\le\sum_e f_e\,P_e(j,j)
\quad\text{for every Bob state }j .
\end{aligned}
$$

Every physical finite word of length $n$ satisfies
$W_n(w)\le nL_{\rm edge}+O(1)$ uniformly in the word.
Consequently, if the certified menu in Theorem 137.1 has
$L_{\rm ret}=L_{\rm edge}$, then the original arbitrary legal
Alice/Bob game has exact value $V=L_{\rm edge}\in K$, and the
constructed infinite path attains it at every horizon.
A finite exact certificate consists of the actual finite return
menu, exact min-plus block products, both LP primal/dual
certificates, the phase computations and a difference-constraint
potential. Equality and closed threshold comparisons follow
by field arithmetic on inputs with such a certificate.

Proof. Strong connectivity of the finite Alice graph permits any
finite legal path to be closed with a return connector from its
endpoint to its starting vertex of length bounded by a fixed
constant, independent of the path. The empirical edge frequencies
of the closed walk satisfy the full LP flow conservation. For the
original word of length $n$, Bob can use a path that moves on its
first transition to any selected $j$, then stays at $j$.
Its cost differs from the sum of the original diagonal edge
payoffs at that $j$ by at most a fixed constant. The closed
connector changes each state's summed diagonal payoff by a
uniform constant. Taking the minimum over $j$ and applying the
global LP yields the claimed upper with $O(1)$ error, including
the prescribed Bob start. Theorem 137.1 supplies the lower on one
legal path. Equality of the two LP values closes the claim.

## 139. Exact first-return occupation when the hub meets every directed cycle

**Theorem 139.1.**
Suppose deleting the hub vertex $v$ leaves an acyclic directed
graph. Then the menu of all first-return walks from $v$ to $v$
is finite and effectively enumerable, with lengths at most
$|V(G_A)|$. Every arbitrary infinite legal Alice path reaches
$v$ within a bounded number of steps and has a suffix which
decomposes into this finite menu. Every finite path likewise
has bounded initial and terminal segments around its full
return decomposition. If the return LP has a certified phase
optimum as in Theorem 137.1 for this full menu, the original game
has exact value $L_{\rm ret}$, whether or not it equals the
coarser edge LP bound.

Proof. Any directed walk avoiding $v$ cannot repeat a vertex
because a repetition would supply a directed cycle in the
deleted graph. This bounds the initial access and each
first-return length, and proves finiteness. For an arbitrary
finite path discard its bounded initial segment before the hub
and final segment after the last full return (if it never
reaches the hub, the entire path length is bounded). Bob can
extend a path across these bounded segments with uniform
cost because the graph is complete. Apply the empirical return
LP upper in Theorem 137.1 to the intervening complete returns.
The matching event-word lower already holds for the original
graph. No choice of Alice path or of legal Bob internal edges
has been excluded.

These results provide finite sufficient certificates for
multivertex primitive Alice inputs using actual return
walks, variable durations and complete Bob. The finite-menu
min-plus products use literal physical payoffs, not a
restriction of Bob's internal paths. The arbitrary primitive
Alice/Bob field-membership question remains open beyond the
stated class and matching certificate.

## 140. A strict multivertex physical occupation gap

**Theorem 140.1.** There is a
primitive two-vertex Alice graph with variable return lengths,
a complete five-state Bob graph, signed actual return costs,
and an irrational attaining event word such that
$L_{\rm ret}=0<L_{\rm edge}$ and no eventually periodic
legal Alice word is optimal.

Proof. Take the signed matrices $M_A,M_B,M_C$ of Theorem 134.1. Alice has two distinct self-loops $A,C$ at
hub $v$ and a two-edge return $B=B_1B_2$ through the other
vertex $u$. These are all graph edges. The graph is strongly
connected and has self-loops, hence primitive. Take actual
single-edge payoff matrices $P_A=M_A$, $P_C=M_C$.
Let $\pi$ be the cyclic permutation $i\mapsto i+1$ modulo five
of Bob states. Set the actual matrices for the two edges
of the return to

$$
P_{B_1}(i,j)=M_B(i,\pi(j)),\qquad
P_{B_2}(i,j)=
 \begin{cases}0,&j=\pi(i),\\40,&j\ne\pi(i).\end{cases}
$$

All entries are physical edge-pair costs in $K$.
For every $i,j$ the intermediate state $k=\pi^{-1}(j)$
in the actual two-edge Bob minimization has cost $M_B(i,j)$.
Every other intermediate state adds $40$ and has total
cost strictly greater than $M_B(i,j)$: the explicit destination row on $B$ is $(0,3,-3,-\sqrt2,\sqrt2)$,
and its off-diagonal costs are $10$ except $c_B(0,1)=-3$.
Thus every entry of $M_B$ is between $-3$ and $13$, a range at
most $16<40$. Consequently the
true min-plus product is exactly $M_B$. The second edge
forces a nontrivial Bob permutation in every attaining
two-edge path, with all other physical edges still legal
and included in the minimization.

The physical return duration vector is $(1,2,1)$.
The return LP is the maximum of the same nonpositive
minimum destination mean divided by the positive average
duration. It is zero exactly at the unique irrational
block frequency $p$ of Theorem 134.1. The exact
event-phase compensation is unchanged because it uses
these true block matrices. Theorem 139.1 applies since
the graph away from the hub is acyclic. It proves the exact
original graph value zero and the attaining path at every
physical horizon.

In contrast, the global edge-occupation LP can choose the
closed two-edge $B$ return repeatedly, with mass $1/2$
on each edge. Every diagonal of $P_{B_2}$ equals $40$,
while the five diagonals of $P_{B_1}$ are exactly
$0,7,10-\sqrt2,10+\sqrt2,10$ in state order. Therefore
$L_{\rm edge}\ge20$.
This is a strict gap between two actual occupation
optimization problems on the same physical graph.
For an eventually periodic legal Alice edge word, the
relative counts of completed return types converge to a
rational distribution: counts of loops and of the first
edge $B_1$ per eventual edge period are integers. The
unique optimum block frequency above is irrational, so
the empirical return LP upper is strictly negative
on every eventual periodic word. Thus none attains zero.

With both prescribed starts at the hub and Bob state zero, at the
complete return boundaries the actual Bob rows
are exactly those of the signed example of §134, so
the two non-discrete projective coordinates persist for
the multivertex graph. Physical time now includes the
extra second edge on every $B$ return. The strict graph
and occupation gap is established with genuine internal
switches and actual variable durations.

## 141. Independent review and physical replay

The return-walk source is ../q61/return-walks.txt, SHA256
1f4906c35cd2704a1df8655f425e9032f5ba93dd10a0620ce8f305e0edf11733. The independent Pro review, task
989eee27-2787-42af-844f-8f1e6df42700, returned observed gpt_6_pro, effort pro
and terminal stop. It accepted the duration LP, actual internal
min-plus concatenation, full graph circulation upper, finite return
menu theorem, and non-discrete projective boundary limit. It required
explicit matrix ranges and diagonal entries for the strict example.
Section 140 supplies those exact entries and the range bound.
The independently reviewed phase proof is the preceding §§132–136.

The native checker ../q61/check.py, SHA256 e4ceb010773ba2f0fc3d1447fd19bab945bf7f5f2bda09cb25cfe7ddd160f998,
reuses ordered quadratic arithmetic and checks all 25 actual
min-plus entries of the two-edge return, uniqueness of each internal
minimizer, the exact strict edge-LP inequality, and 250 physical
return boundaries over 296 real edges. It exits successfully. This
finite replay corroborates the explicit realization and its algebra.
The previous phase certificate and the proofs above establish the
unbounded horizon statements. Both fixed and free initial endpoints
retain the original asymptotic objective. The broader arbitrary
primitive Bob graph and field-membership question remain open.

## 追加锚（本行以下为增补区）

## 142. Scope: finite renewal computation and a separate prefix obstruction

Use Meyerovitch–Young, *Rationality and computability of the covering
radius for sofic shifts*, arXiv:2603.21449v1, §§2.2, 4 and Question 6.1.
Graphs are finite directed multigraphs, loops are allowed, and Bob chooses
his whole legal walk after seeing Alice's whole walk. The displayed
finite-word optimization leaves both Bob endpoints free. The prose just
before that display repeats Alice's graph letter for Bob; the display,
and the matrix proof below, use Bob's graph. Write

$$
 W(w)=\min_{q\in\mathcal W_{|w|}(G_B)}\sum_tP(q_t,w_t),\qquad
 F_n=\max_{w\in\mathcal W_n(G_A)}W(w),\qquad V=\lim_nF_n/n.
$$

Theorem C concerns integer payoffs and extends by scaling to rational
payoffs. The results here concern a recognizable subclass over
$K=\mathbb Q(\sqrt2)$, with its positive embedding, and establish neither
unrestricted assertion of Question 6.1.

The comparison sources are main
`d640932c76fbe70fd4672b594d7c2d9818960e0e` and Theory
`8cc022cc1f63b6e7f7c0fc8aa52cf8f7f626bd32`. Continuation II §100 already
uses a witness, a bound on simple reset cycles and physical durations to
obtain a finite cutoff. Sections 132–133 compute exact event-phase
compensation, retaining rational ties and unattained irrational endpoints,
and give an occupation optimum under a phase-adjusted cycle certificate.
Sections 134–135 supply signed physical examples and non-discrete rows.
Sections 137–140 retain every internal Bob walk in return products and
use real durations; deleting the hub makes the complete physical
first-return menu finite. We retain these principles. The new
recognizable renewal hypotheses below supply a different sufficient
upper bound, without requiring the event-phase occupation certificate.
Continuation I §66 already supplies observable-register and fixed closed
threshold obstructions; the separation method used below is credited to
that predecessor.

In main, `MeyerovitchYoungQ61Complete.matrixMinimum_spec` and
`finite_horizon_reduction` treat the original physical optimization.
`Q61AssignmentGuards.endpointScores_spec`, `matrixMinimum_eq_inf`,
`endpointUpdate_eq_assignment_iff`, `assignment_certificate`,
`endpointUpdate_difference` and `walk_assignment_certificate` supply
the endpoint and assignment framework. `Q61FiniteIntermarkCap` gives
same-length dominated replacements under its own hypotheses, including
arbitrary monotone terminal readouts; it is not a word-preserving Boolean
quotient theorem. `MeyerovitchYoungQ61CycleValue` concerns a particular
subcritical reachable-score graph, and `MeyerovitchYoungQ61DFAIntersection`
concerns its particular integer delimiter encoding. Neither is a
universal finite quotient of the irrational rows below.

The mathematical sources for this addition are `q61/proof.txt`
(SHA256 `e7962c740c0516c6c94854381840fb9905e71d2a2887eb27ed4069d40966e0c8`)
and the owner's `q61-distinct-reset-cycles-proof.txt`
(SHA256 `69e021fae1c65f35af3ed721398ac35e79284ca3903400729facd3a0a96044c2`).
The endpoint normalization, detailed cutoff proof and exact replay below
were independently checked for this appendix. These are mathematical
proofs with native arithmetic evidence, not newly compiled Lean theorems.

## 143. The recognizable physical class and its terminal phases

Put $\alpha=\sqrt2$, $L=1+\alpha$, and
$x(D,E)=(-D-E,D,E)$. Bob has vertices $0,1,2$ and every directed
edge, including loops. Alice has a hub $H$, five distinct hub loops
$I,X^+,X^-,Y^+,Y^-$, and $r\ge1$ directed petals from the hub to
itself. A petal is a chain of length $\ell_s\ge1$; its interior
vertices have no alternative incident choices, and different petals
have disjoint interiors. Its actual edge matrices are finite inputs.

For the five loops require

$$
 P_a(i,j)=q_a(j)+C_a(i,j),\quad C_a(i,i)=0,\quad
 C_a(i,j)\ge20\ (i\ne j),
$$
$$
 q_I=0,\quad q_{X^+}=(-1,1,0),\quad
 q_{X^-}=(\alpha,-\alpha,0),\quad
 q_{Y^+}=(-1,0,1),\quad q_{Y^-}=(\alpha,0,-\alpha).
$$

Compute every petal's literal min-plus product, requiring

$$
 J_s(i,j)=h_s-b_s(i)+v_s(j),\quad
 b_s=x(\beta_s,\gamma_s),\quad 0\le\beta_s,\gamma_s\le L,
 \quad v_s=x(D_s,E_s),\quad 0\le D_s,E_s<L. \tag{143.1}
$$

All parameters belong to $K$. Product calculation and all these
conditions are finite exact tests. Alice is strongly connected through
the hub and has the loop $I$; Bob has a positive adjacency matrix.
Both graphs are primitive. The physical first returns to $H$ are
the five loops and the petals. A loop word followed by a petal is a
first return to the *reset set*; its loop part is not bounded a priori.
This distinguishes the cutoff below from merely enumerating physical
first returns to the hub.

For a row $A$, the exact update and product law are

$$
 \Phi_e(A)_j=\min_i(A_i+P_e(i,j)),\qquad
 (P_u\otimes P_v)(i,j)=\min_k(P_u(i,k)+P_v(k,j)). \tag{143.2}
$$

Splitting and concatenating attaining Bob walks proves these formulas;
every intermediate vertex is retained. A prescribed Bob start uses a
zero entry there and infinity elsewhere; a free start uses the zero row.
The terminal readout is always the minimum of the resulting row.

Starting just after a reset of type $t$, use row $v_t$. For any
loop word $w$, let $A_t(w)=\Phi_w(v_t)$ and set

$$
 c_{t,s}(w)=\min_i(A_t(w)_i+h_s-b_s(i)),\qquad
 d_s(w)=|w|+\ell_s.
$$

The output is **exactly** $c_{t,s}(w)\mathbf1+v_s$. Thus these
$c$'s add as normalized scalar increments. They are not, in general,
the free-terminal costs of the arcs. For a sequence of completed resets,
starting from the zero row, write its first increment as $c_{*,s_1}$.
Its exact free-terminal cost is

$$
 c_{*,s_1}+\sum_{j=2}^m c_{s_{j-1},s_j}
                  +\min_i v_{s_m}(i). \tag{143.3}
$$

The state-specific last term must be retained for exact word scoring.
It is uniformly bounded and therefore does not change a rate. The
common-reset subcase is $v_s=0$ for every $s$, when the last term
vanishes and the scalar sum itself is the exact cost at completed resets.

Let $S(A)=\frac13\sum_iA_i$. The diagonal candidates in (143.2)
give $S(\Phi_a(A))\le S(A)$ for every finite row and every loop,
whether or not other Bob paths minimize. Since $S(v_t)=S(b_s)=0$,

$$
 c_{t,s}(w)\le h_s+S(A_t(w))\le h_s. \tag{143.4}
$$

This bound covers all loop words, all clipping and all tied predecessors.

## 144. Actual dense phase reachability and an effective positive witness

On $x(D,E)$ with $0\le D,E<L$, the spread is at most
$3L<8<20$. Every off-diagonal candidate is strictly larger than its
diagonal candidate. Therefore the following are literal min-plus
updates: use $X^+$ if $D<\alpha$, otherwise $X^-$, obtaining
$D\mapsto D+1\pmod L$ in $[0,L)$, while fixing $E$. Use
the analogous rule for $Y$. The equality branch $D=\alpha$ uses
$X^-$ and reaches zero exactly. The loop $I$ fixes every such row.

Since $1/L=\alpha-1$ is irrational, the two coordinates can be
advanced separately to a dense subset of the square, from zero or from
any $v_t$. The projective coordinates relative to Bob state zero are
$(2D+E,D+2E)$; their linear map has determinant three. This is a
two-dimensional physical projective set. It does not assert that the
dynamics cannot be diagonalized by changing coordinates, or that the
maximizing positive-rate periodic word has a dense orbit.

For these balanced words the scalar reward is exactly

$$
 h_s+\min(-D-E+\beta_s+\gamma_s,
                  D-\beta_s,E-\gamma_s). \tag{144.1}
$$

Its supremum is $h_s$, including targets at $\beta_s=L$ or
$\gamma_s=L$, approached from below. Equality requires
$(D,E)=(\beta_s,\gamma_s)$; density never supplies an exact hit.
If $h_s>0$, exact enumeration of balanced words therefore finds a
strictly positive reward and terminates.

For an explicit common-reset bound let $h=h_{\max}>0$,
$\eta=\min(h,L/2)$, and choose the first continued-fraction
denominator $q\ge16L/\eta$ of $1/L=[0;2,2,\ldots]$.
The recurrence gives $q<48L/\eta$. The $q$ orbit points are a
circle net of radius at most $3L/(2q)$: compare them with the grid
of a convergent $p/q$, using $|1/L-p/q|<1/q^2$.
Move each target into $[\eta/8,L-\eta/8]$; its movement is at most
$\eta/8$. The net error is at most $3\eta/32<\eta/8$, so
there is no wrap and the original target error is less than $\eta/4$.
Two blocks of at most $q-1$ rotations then give a reward
$c_0\ge h/2>0$, with duration at most
$2(q-1)+\ell_s$. Enumeration uses exact comparisons throughout.
The same net can be translated for a prescribed initial phase; qualitative
density alone already proves termination in the distinct-phase theorem.

## 145. Exact common-reset cutoff

**Theorem 145.1.** In the subcase $v_s=0$, if
$h_{\max}\le0$, then $V=0$. If $h_{\max}>0$, find a
physical excursion with reward $c_0>0$, duration $d_0$, and
rate $\mu=c_0/d_0$. Put

$$
 N=\lfloor h_{\max}/\mu\rfloor.
$$

Then

$$
 V=\max_{s,w:\ |w|+\ell_s\le N}
                  \frac{c_s(w)}{|w|+\ell_s}\in K. \tag{145.1}
$$

Proof. Every reset returns the normalized row to zero, so complete
excursions add exactly. By (143.4), an excursion with duration $d>N$
has rate at most $h_{\max}/d<\mu$, including when the quotient
defining $N$ is an integer. The witness itself has $d_0\le N$.
Thus the finite maximum $\lambda\ge\mu$ bounds every excursion
reward by $\lambda d$.

A final loop word has free-terminal cost at most its mean, hence at most
zero. A final unfinished petal adds at most a fixed constant: extend an
attaining prefix Bob path along at most $\ell_{\max}$ actual edges.
Consequently every word has cost at most $\lambda n+O(1)$. Repeat
a maximizing excursion. Its completed periods add exactly, and every
unfinished period has bounded length and bounded payoff, giving
$W(\text{prefix}_n)=\lambda n+O(1)$ at every physical horizon.

If $h_{\max}\le0$, all complete excursions and every terminal loop
word have nonpositive cost, so $F_n\le O(1)$. The loop $I^n$
fixes zero and attains zero at the hub. This proves $V=0$, including
the inclusive equality case. In particular a periodic attaining word is
available in this branch as well. $\square$

The explicit witness above gives
$N\le4q+2\ell_{\max}=O(\ell_{\max}+1/\min(h,1))$.
Direct depth-first enumeration takes $O(r5^N)$ ordered-field
operations after the actual petal products have been computed, and
$O(N+r)$ field storage. This is not a polynomial-time bound in the
binary input length. If that length is $B$, a selected path sum of
at most $N$ input entries has rational-pair bit length
$O(B+\log N)$, by using a common denominator of the finite input.

## 146. Exact cutoff with distinct reset outputs

**Theorem 146.1.** For the full class (143.1), $V=0$ if
$h_{\max}\le0$. Otherwise choose a reset type $t$ with
$h_t=h_{\max}$, and a balanced self-arc with
$c_{t,t}(w_0)>0$, obtained by the terminating search in §144.
Let $\mu=c_{t,t}(w_0)/d_t(w_0)>0$ and put

$$
 N=\left\lfloor\frac{r h_{\max}}{\mu}\right\rfloor. \tag{146.1}
$$

Enumerate every arc $t\to s$ of physical duration at most $N$,
using its actual min-plus reward. The largest reward-to-duration ratio
of a directed cycle in this finite multigraph is exactly $V\in K$.
An ultimately periodic legal Alice word attains it at every physical
horizon. These assertions hold for fixed or free Alice and Bob starts,
always with free terminals.

Proof. Consider first the possibly infinite reset multigraph containing
every loop word followed by every next petal. Each simple directed cycle
has at most $r$ arcs and, by (143.4), total scalar reward at most
$r h_{\max}$. If its total physical duration exceeds $N$, its
rate is strictly less than $\mu$. Every simple cycle with rate at
least $\mu$ therefore has total duration at most $N$, and hence
every one of its positive-duration arcs is enumerated. The positive
self-witness is itself enumerated. The maximum cycle ratio
$\lambda\ge\mu$ exists in the finite graph. Every unrestricted
simple cycle has rate at most $\lambda$; cycle decomposition gives
the same bound for every closed reset walk. Notice that it is the
*total duration of a competitive simple cycle* which is bounded. An
individual arc cannot be discarded merely because its own rate is low.

After the first reset, decompose any finite reset-state path into simple
cycles and a remaining open simple path. The latter has at most
$r-1$ arcs, whose total reward is at most $(r-1)h_{\max}$,
even though their total duration may be arbitrarily large. The first
reset from zero has reward at most $h_{\max}$. The last loop
segment has free-terminal cost at most zero from its normalized phase;
an unfinished petal has a bounded additional cost. Equation (143.3)
also retains the bounded final phase term at an exact return. Since
$\lambda>0$, all durations omitted from the cycle bound can be
absorbed into $\lambda n$. This gives
$F_n\le\lambda n+O(1)$, including words with no reset.

Reach the start phase of a maximizing cycle by taking its petal once,
then repeat the cycle. The scalar increment per period is its exact
cycle reward; the starting and ending phase coincide, so the terminal
phase correction is the same at every period boundary. Every partial
period has bounded length and payoff. Thus
$W(\text{prefix}_n)=\lambda n+O(1)$ for all $n$.

If $h_{\max}\le0$, completed reset increments are nonpositive.
The same mean and terminal bounds give $F_n\le O(1)$. From the
hub, $I^\infty$ fixes zero. From another initial Alice vertex,
reach the hub, take one entire petal and then use $I^\infty$, which
fixes its phase. This is ultimately periodic and has value zero.

For completeness, any initial Alice chain fragment has uniformly
bounded length. Its finite output row is within a fixed sup norm of
zero, and all subsequent min-plus products preserve that comparison by
monotonicity and additive homogeneity. This transfers uniform upper
bounds from the hub and gives access for the lower construction. For
any nonempty physical word completeness of Bob's graph gives

$$
 0\le W^{\rm fix}(w)-W^{\rm free}(w)
 \le \max_{e,i,i',j}|P_e(i,j)-P_e(i',j)|. \tag{146.2}
$$

Replace the first edge of a minimizing free-start Bob path by the edge
from the prescribed start to the same first destination. Every remaining
edge is unchanged and legal. This proves (146.2), and transfers the
asymptotic assertions, without identifying fixed-start and free-start
finite hitting events. Finally enumerate simple cycles in the finite
graph and compare their field rewards divided by positive integer
durations. Exact field arithmetic, order and floor are computable, so
the algorithm terminates and decides equality and both closed
comparisons of $V$ with any supplied threshold in $K$. $\square$

## 147. A common-reset primitive example of value one third

Use the five loop matrices of §143, with off-diagonal fees
$C^0+aD$, for $a=0,1,2,3,4$ in the displayed loop order, where

$$
 C^0=\begin{pmatrix}0&20&21\\22&0&23\\24&25&0\end{pmatrix},\qquad
 D=\begin{pmatrix}0&1&2\\3&0&4\\5&6&0\end{pmatrix},
$$

and all diagonals are zero. Let the one reset petal be $RT$,
$H\to U\to H$, and define its physical matrices by

$$
 u=(2,0,1),\quad v=(0,1,-1),\quad t=(0,2,1),\qquad
 P_R(i,j)=u_i+v_j,\quad P_T(i,j)=t_i.
$$

Its actual product is $J(i,j)=u_i$, because
$\min_k(v_k+t_k)=\min(0,3,0)=0$. Both minimizing intermediate
states $0,2$ remain legal and are retained. This is (143.1) with
$h=1$, $(\beta,\gamma)=(1,0)$, $v_s=0$, and duration two.

The excursion rewards for loop words
$\varepsilon,I,X^+,X^-,Y^+,Y^-$ are respectively
$0,0,1,-\alpha,0,1-\alpha$. The positive excursion $X^+RT$
has rate $1/3$ and gives the exact cutoff $N=3$, so
$V=1/3$. Equivalently every excursion costs at most one, the
only duration-two excursion costs zero, and all other ones have
duration at least three.

Prescribe Alice start $U$ and Bob start zero. The compulsory first
edge $T$ produces row zero both from that fixed Bob start and from
a free Bob start. Its one unit of physical time is retained. Therefore

$$
 W(TwRT)=\min_i(A(w)_i+u_i),\quad A(w)=\Phi_w(0), \tag{147.1}
$$

under both Bob conventions. In particular
$W(TRT)=W(TX^+X^+RT)=0$, $W(TX^+RT)=1$, and
$W(TX^-RT)=-\alpha$. Equality really belongs to the closed
threshold considered next. The infinite word $T(X^+RT)^\infty$
attains $1/3$ at every physical horizon.

The principal absolute mixed two-by-two differences of $C^0$
include $42,45,48$. A constant off-diagonal-toll matrix has only
the nonzero magnitudes $|c|,2|c|$; row and column offsets cancel
from mixed differences and independent permutations preserve their
absolute multiset. Thus even $C^0$ has no such common-toll form
under those operations. This excludes that specific gauge, not arbitrary
nonlocal encodings.

## 148. A strict optimum requiring distinct physical reset phases

Use constant off-diagonal loop fees twenty. Take

$$
 v_1=0,\quad v_2=x(1,0),\quad b_1=v_2,\quad b_2=0,\quad
 h_1=1,\ h_2=2,\quad \ell_1=1,\ \ell_2=2.
$$

Petal one is a hub loop with matrix $J_1(i,j)=1-b_1(i)$.
Petal two consists of actual edges $R_2,T_2$ with
$P_{R_2}(i,k)=2$ and $P_{T_2}(k,j)=v_2(j)$. Thus its
literal product is $J_2(i,j)=2+v_2(j)$, with all three
intermediate Bob vertices tied. Both graphs remain primitive.

For immediate petals, the exact normalized increment table is

$$
 (c_{t,s}(\varepsilon))_{t,s}
       =\begin{pmatrix}0&2\\1&1\end{pmatrix}.
$$

Column two has output phase minimum $-1$. Its actual terminal
costs from these initial rows are therefore respectively one and zero,
not the scalar increments two and one. Column one's phase minimum is
zero. This explicitly illustrates (143.3).

Alternating the immediate petals gives scalar reward three in physical
duration three and returns to its starting phase. Starting from zero,
the actual period $R_2T_2J_1$ even returns the row to
$3\mathbf1$. Every arc has reward $c\le h_s=\ell_s\le d_s$,
so $V=1$. The period and its partial prefixes attain this rate
at every physical horizon, with a bounded error.

Using only petal one repeatedly is strictly worse even if arbitrary
loop words are inserted: the immediate self-arc has reward zero, and
each nonempty one has rate at most $1/2$. For petal two, the
immediate self-arc has reward one in duration two, and every nonempty
self-arc has rate at most $2/3$. The same bounds extend to
nonperiodic concatenations of those self-arcs; long unfinished loop
segments have nonpositive normalized terminal cost and unfinished
petals add only a constant. Pure loop words have value at most zero.
Thus an optimizer using a single reset type cannot attain one. A cycle
through distinct actual phases is needed; maximizing a single
petal recurrence does not compute this example's value.

The immediate type-two self-arc supplies $\mu=1/2$. Theorem 146.1
gives $N=8$. The native exact enumeration below checks that complete
cutoff, rather than inferring the alternating optimum from a selection
of short words alone.

## 149. One closed pointwise threshold has no finite Boolean observer

In the physical example of §147 define
$\mathcal L_0=\{w\text{ legal from }U:W^{\rm fix}(w)\ge0\}$.
This language is not regular. More strongly, no fixed finite number of
control states decides it from the original edge word, even if all
transitions and the final decision may depend arbitrarily on the exact
time. The same statement holds with free Bob start.

First choose any $m$ distinct reachable balanced $X$ phases in
$(0,1/8)$. Prefix them by the actual edge $T$, and pad them
with $I$ to a common length at the hub. Their exact rows are
$(-d,d,0)$; time padding changes none of them. For $d<d'$, put
$\delta=d'-d$. Follow the balanced $X$ rotation from $d$
until it lands at $y\in(2-\delta,2)$. Use that literal common
suffix on both prefixes. Its two phase tracks remain in
$[0,L)$ and $[\delta,L+\delta)$, so their row spreads are
less than $2(L+\delta)<6<20$. Every step is therefore the true
diagonal min-plus update on both tracks, including all competing Bob
paths. Appending the actual $RT$ gives costs

$$
 \min(2-y,y,1)=2-y>0,\qquad
 \min(2-y-\delta,y+\delta,1)=2-y-\delta<0.
$$

Thus these $m$ same-time prefixes have pairwise distinct right
residuals for the single threshold. Equal control states at equal time
would remain equal after any common suffix, even with time-dependent
rules, contradicting this separation. Since $m$ is arbitrary, a
fixed finite controller is impossible. A DFA is a special case, and
determinization also excludes finite nondeterministic recognition.

The one readout observes both projective coordinates. To see this,
choose $m$ distinct reachable $X$ phases and $m$ distinct
reachable $Y$ phases in $(0,1/8)$. Pad each block separately
to a common length $k$. The $m^2$ prefixes
$Tu_iI^{k-|u_i|}v_jI^{k-|v_j|}$ all have physical length
$2k+1$ and row $x(d_i,e_j)$. Their reset readout is

$$
 c(D,E)=\min(2-D-E,D,1+E). \tag{149.1}
$$

For two prefixes with $d<d'$, let $\delta=d'-d$, and take a
balanced $X$ word from $d$ landing in $(L-\delta,L)$.
Its first letter is $X^+$; replace just that letter by $X^-$.
Every nonempty partial $D$ is now its former value minus $L$.
The final values on the two tracks are negative and positive,
respectively, both of magnitude less than $1/8$. Both unchanged
$E$'s lie in $(0,1/8)$, so (149.1) has strictly opposite signs.
All intermediate row spreads are less than eight, so the claimed
translations are actual minima on both inputs.

If $D$'s coincide, order the $E$'s as $e<e'$, put
$\delta=e'-e$, and take a balanced $Y$ word from $e$
landing in $(\alpha-\delta,\alpha)$. Replace its first $Y^+$
by $Y^-$. The two final $E$'s lie strictly below and above
$-1$. The common $D\in(0,1/8)$ and the first term in
(149.1) are positive, so $1+E$ separates the signs. Again the
intermediate spread is less than eight. Consequently all $m^2$
same-time residuals are distinct. The exact equality words in §147
are accepted; none of these arguments substitutes a strict threshold.

This rules out finite Boolean observation preserving the original word
and exact threshold, with a free exact clock. It does not rule out the
existing finite min-plus automaton with numerical endpoint scores, an
unbounded numerical accumulator, arbitrary nonlocal encodings, or a
finite graph computing only the optimal rate. In fact each individual
finite-word threshold is computable by (143.2). Nonregularity is not
undecidability.

## 150. What the finite graph transfers, including zero temperature

Expand each retained arc into a separate chain of its actual positive
integer duration, with its original physical labels. Put its scalar
increment on the last edge and zero on the other edges. In the
distinct-phase case retain its reset-state endpoint and terminal output
$\min v_s$. At completed returns this gives (143.3) exactly on
represented paths; in the common-reset case no terminal correction is
needed. Finite partial chains have a uniformly bounded discrepancy from
their physical cost. Maximum cycle ratio is exactly the original
optimal rate. Nothing in this construction identifies the discarded
excursions' wordwise hitting behavior. In the distinct-phase case a
cutoff argument excludes long competitive *simple cycles*, rather than
proving every omitted arc has low individual rate.

For the original physical language, count every legal Alice word once,
from a fixed allowed start, and let

$$
 Z_n(t)=\sum_{|w|=n}\exp(tW(w)),\qquad
 P(t)=\lim_n n^{-1}\log Z_n(t),\quad t>0.
$$

This limit exists in these classes. For hub-to-hub words and free Bob
start, $W(uv)\ge W(u)+W(v)$, by restricting any whole Bob path
to its two parts. Thus their partition sums are supermultiplicative.
The loop $I$ makes them nonzero at every length and bounded edge
payoffs give an exponential upper bound, so Fekete's lemma applies.
Any hub-start word can be closed along the rest of its current petal
using at most $\ell_{\max}$ extra edges. Its cost drops by at most
$C=\ell_{\max}\max_{e,i,j}|P_e(i,j)|$. Recovering the original
word as a prefix yields

$$
 Z_n^{HH}\le Z_n^{H,\mathrm{all}}
       \le e^{tC}\sum_{j=0}^{\ell_{\max}}Z_{n+j}^{HH}.
$$

Hence the same pressure limit holds with a free terminal. Bounded
initial fragments, sup norm comparison of finite initial rows, and
(146.2) transfer it to the other stated starts. Fixed or free Alice
starts change word counts by at most a fixed factor. Since the number
of words from a fixed start is at most $(5+r)^n$, the largest term
and the rate theorem give

$$
 tV\le P(t)\le tV+\log(5+r),\qquad
 \lim_{t\to\infty}P(t)/t=V.
$$

The finite expanded return graph has the same zero-temperature slope,
its maximum cycle mean, by the cycle decomposition upper bound and
repetition lower bound. For $h_{\max}\le0$, the actual loop
$I$ gives a finite zero-reward rate graph after access. There is no
assertion of equality of finite-temperature pressures, entropies,
multiplicities, languages or exact finite-horizon maxima between the
expanded graph and the whole physical game.

## 151. Independent finite evidence and remaining boundary

The accompanying independent `replay.py` imports no proposed checker.
It uses exact rational pairs and sign comparison by rational square
tests, without floating point. It verifies literal petal products and
all their internal minimizer ties, 2,472 endpoint-row comparisons
against exhaustive offline Bob vertex paths, 1,806 fixed/free-start
bound cases, the six excursions in §147's cutoff, exact equality hits,
and physical prefixes of the attaining words. Long unbalanced words
also exercise thirty off-diagonal minimizing occurrences; diagonality
is used only where proved by a spread bound.

For §148 it covers all 234,374 arcs in the duration-eight cutoff by
exact row aggregation with preserved word multiplicities, checking
2,508 distinct row/target cases. Keeping the best arc for each fixed
source, target and duration is safe for cycle-ratio maximization. The
finite cycle maximum is exactly one, attained by the physical
$R_2T_2,J_1$ cycle. Terminal-phase costs are checked separately
from scalar increments. At a common physical time it constructs
sixteen two-coordinate grid prefixes and checks all 120 separating
suffixes, with maximum suffix duration 156 in that finite fixture.
It also checks closed-endpoint positive witnesses and the nonpositive
branch. These checks corroborate the formulas; the proofs above, not
finite sampling, establish density, termination, cutoff and nonregularity.

The source audit independently retrieves the original v1 HTML and
compares immutable local Git blobs at the two fixed pins. The source
and replay manifests retain the exact objects, claims and native
process exits. No Lean build, Git mutation, worktree, posting or further
dispatch is part of this audit. The appendix is prepared for tracking;
it has not been staged, committed or appended to the source repository.

General nonsynchronizing primitive matrices, arbitrary projective
couplings and the unrestricted Question 6.1 exact-value and
field-membership assertions remain outside these results. Exact
asymptotic rate computation and failure of a finite pointwise Boolean
recoding coexist on the same common-reset primitive example.

## 追加锚（本行以下为增补区）

## 152. Reversible guarded assignments on two dense coordinates

**Theorem 152.1 (Physical closed-threshold assignment game).** There is
a primitive one-state Alice graph with nine labelled loops and a
complete three-state primitive Bob graph with weights in
$K=\mathbb Q(\sqrt2)$. For the actual offline game, starting with
all three Bob endpoint costs zero and minimizing over both free
endpoints, the exact horizon maxima and limiting value are zero.
Its mean-preserving dynamics from the specified start reach two
independent dense projective coordinates in the closed unit square.

Proof. Put $\theta=\sqrt2-1$ and
$\mathcal D=\{\theta,\theta-1,-\theta,1-\theta\}$. Alice has the
letters $I,X_\delta,Y_\delta$ for $\delta\in\mathcal D$.
For $a=\max(0,-\delta)$ and $b=\min(1,1-\delta)$ the cost matrix
of $X_\delta$ is
$$
 \begin{pmatrix}0&b&1\\-a&0&1\\0&1&0\end{pmatrix}
 + \mathbf1(-\delta,2\delta,-\delta)/3 .
$$
The $Y_\delta$ matrix swaps indices 1 and 2 in rows and columns.
The matrix for $I$ is
$\left(\begin{smallmatrix}0&1&1\\0&0&1\\0&1&0\end{smallmatrix}\right)$.
Every pair of Bob states supplies one legal edge. Both graphs
have positive adjacency matrices. Write $M_e$ for the matrix
of $e$. The actual endpoint vector satisfies
$$
 A(\varnothing)=0,\qquad A(we)_j=\min_i(A(w)_i+M_e(i,j)),
 \qquad W(w)=\min_j A(w)_j .
\tag{152.1}
$$
Splitting the competing Bob paths at their last edge gives
the recurrence for the full offline response.

Define $\mu(A)=(A_0+A_1+A_2)/3$,
$x=A_1-A_0$, and $y=A_2-A_0$. The three diagonal candidates
sum to $3\mu(A)$, so $\mu$ is nonincreasing at every step.
Equality holds exactly when all diagonal candidates minimize
their respective columns. Direct comparisons give the closed
guards
$$
\begin{array}{c|c|c}
 &\text{guard}&\text{next coordinates}\\ \hline
 I &[0,1]^2 &(x,y)\\
 X_\delta &(x,y),(x+\delta,y)\in[0,1]^2 &(x+\delta,y)\\
 Y_\delta &(x,y),(x,y+\delta)\in[0,1]^2 &(x,y+\delta).
\end{array}
\tag{152.2}
$$
For $X_\delta$ the first column imposes $x\ge a$ and $y\ge0$,
the second imposes $x\le b$ and $x-y\le1$, and the third
imposes $y\le1$ and $y-x\le1$. The last difference constraints
hold throughout the indicated rectangle. Each letter has
zero diagonal sum and every permutation sum is nonnegative,
as can be seen by applying the minimizing diagonal at a guard
point. In particular the assignment bound is exactly zero.

From zero, $W(w)\le\mu(A(w))\le0$, and $I^n$ gives zero.
Moreover $W(w)\ge0$ requires every step to preserve the mean
and the final coordinates to be zero. These conditions also
suffice. Forward rotations by $\theta$ modulo one, implemented
with $\delta=\theta$ or $\theta-1$, generate a dense orbit
in each coordinate independently. The nonuniformity of the
switching costs is witnessed already by $I$. Its three pair
sums $M(i,j)+M(j,i)-M(i,i)-M(j,j)$ are $1,1,2$. They are
invariant under a Bob state potential and, as a multiset,
under relabelling, whereas a common pair toll gives equal sums.

## 153. Sharp state complexity of the closed zero test

**Theorem 153.1 (Quadratic finite-observer state complexity).**
On the game of Theorem 152.1, any deterministic observer for
the predicate $W(w)\ge0$ on words of length at most $N$ needs
at least $(\lfloor N/4\rfloor+1)^2$ states at a single time,
even with a free clock and time-dependent transitions.
There is an observer with at most $(2N+2)^2+1$ states.
An exact implementation uses $2\log_2 N+O(1)$ bits of
working state and polynomial time in $\log(N+2)$ per step.

Proof. For $0\le a,b\le k$, form a length $2k$ word with
$a$ forward $X$ rotations and $k-a$ idle steps, followed by
$b$ forward $Y$ rotations and $k-b$ idle steps. The terminal
coordinates are $(\{a\theta\},\{b\theta\})$ and are distinct.
Reverse the word and invert each letter by negating its
increment. The same guards hold in reverse, so the inverse
suffix of length $2k$ brings that prefix to score zero.
With any other prefix from the family the same suffix either
causes strict mean loss or leaves a nonzero displacement.
Equation (152.2) then rules out $W\ge0$. Taking $k=\lfloor
N/4\rfloor$ gives the bound at one common clock time.

The upper bound records the two coordinates and an absorbing
failure state. At horizon $N$ each coordinate is either
$\{j\theta\}$ for $|j|\le N$ or the literal endpoint 1.
One can use a net rotation count and a boundary bit, with
$O(\log(N+2))$ bits for the integer arithmetic on each
coordinate. Alternatively, store the two integer coefficients
of each element of $K$ for the sign comparisons. To attain
the stated working-memory count, keep the count and endpoint bit
as the persistent state, and compute each transition from those
states and the letter using exact quadratic arithmetic. This
gives the claimed finite observer bound and per-step
bit complexity. In particular the language of closed zero
words is nonregular.

## 154. Pressure contributed by the literal closed endpoints

**Theorem 154.1 (Exact pressure intercept on the same graph).**
Let $Z_n(t)=\sum_{|w|=n}\exp(tW(w))$ and
$P(t)=\lim_{n\to\infty}n^{-1}\log Z_n(t)$ for $t>0$.
The limit defining $P$ exists, and
$$
 \lim_{t\to\infty}P(t)=\log(1+8/\sqrt3).
\tag{154.1}
$$
Restricting (152.2) to half-open phase representatives
$[0,1)$ prunes the closed tie lifts and gives tight-word
entropy $\log5$.

Proof. In one coordinate the orbit of zero under tight moves
is an integer line with the vertex at index zero duplicated
as the two literal phases 0 and 1. Each of the two zero
vertices joins $-1$ and 1, and the other line edges are
unchanged. Call its adjacency $A_D$. To verify the duplication,
the phase $\theta$ can take $-\theta$ to zero or $1-\theta$
to one. At either zero vertex the two neighbors are the
phases $\theta$ and $1-\theta$. All other orbit points have
the unique forward and backward choices. The two-coordinate
tight graph from the physical start is the Cartesian square
of this graph with one $I$ loop at every vertex.

Let $r=1/\sqrt3$ and $\lambda=4/\sqrt3$. Set $f=1$ on the
two zero vertices and $f(j)=2r^{|j|}$ elsewhere. Direct
substitution gives $A_Df=\lambda f$. This is a strictly
positive square-summable eigenfunction. The weighted
inequality $2uv\le t u^2+t^{-1}v^2$, with $t=f(v)/f(u)$
on an edge from $u$ to $v$, bounds the quadratic form in
absolute value by $\lambda$ times the squared norm.
Therefore the two-coordinate adjacency
$B=I+A_D\otimes I+I\otimes A_D$ has norm
$\Lambda=1+2\lambda$, attained by $f\otimes f$.
The ordinary unduplicated line has norm at most 2 by the
same edge inequality with constant weights.

Let $C_n$ count actual length-$n$ tight words from zero.
Their endpoint support has at most $(2n+3)^2$ vertices.
Weighted path summation against $f\otimes f$ gives
$C_n\ge(3/4)\Lambda^n$ since the weight at the start is
one and its supremum is $4/3$. Applying Cauchy–Schwarz
to $B^n$ of the starting vector gives $C_n\le(2n+3)\Lambda^n$.
For arbitrary starts in the square, partition each phase
interval by 0, 1 and the at most $2n+3$ points
$\{-j\theta\}$ with $|j|\le n+1$. Each open interval
and each singleton fixes the length-$n$ guard menu,
because wrap tests use only these cuts. Every starting
orbit has the same duplicated line or the ordinary
line in each coordinate. Hence the number $T_n$ of
words tight from some start obeys
$$
 C_n\le T_n\le(4n+7)^2(2n+3)\Lambda^n.
\tag{154.2}
$$

For positive $t$ let $B_0$ be the largest absolute difference
between entries of one row of any letter matrix. Comparing
columns using a minimizing row shows that endpoint spread
after any nonempty step is at most $B_0$. The compact centered
set of rows of that spread is invariant under the maps
followed by centering. It contains the centered square,
since $I$ fixes every row there. Let $\ell(w)$ be minimum
total mean loss over this compact set and put
$Q_n(t)=\sum_{|w|=n}e^{-t\ell(w)}$. The minimum is
attained and $\ell(uv)\ge\ell(u)+\ell(v)$,
so $Q_{n+m}\le Q_nQ_m$. The recurrence is nonexpansive
in the sup norm because it is monotone and commutes with
addition of a common constant. A centered initial vector
has sup norm at most $B_0$, so its accumulated mean
loss differs from the physical zero-start loss by at
most $B_0$. The terminal minimum lies within $B_0$ of
the mean. Thus $e^{-2tB_0}Q_n(t)\le Z_n(t)\le Q_n(t)$,
and by subadditivity $P(t)=\inf_n n^{-1}\log Q_n(t)$.
For fixed $n$, $\ell(w)=0$ exactly for tight words from
some start, so $Q_n(t)\to T_n$ as $t\to\infty$.
Equation (154.2) gives $\limsup_{t\to\infty}P(t)\le\log\Lambda$.
Physical tight words have $W(w)\ge-2/3$, giving
$Z_n(t)\ge e^{-2t/3}C_n$ and the matching lower bound.
With half-open guards there are two tight moves in
each coordinate and one idle at every phase, for
exactly $5^n$ words. The two entropies differ because
the literal endpoints contribute the extra paths
in (154.2).

## 155. Provenance of the reversible assignment example

The physical score is the offline score in Meyerovitch–Young,
arXiv:2603.21449v1, §4 (6) and Question 6.1. The construction
uses the guard-matrix synthesis and assignment bound of the
first volume. The new example relates the same closed guards
to exact observer state complexity and a pressure intercept.
The horizon optimum for this example is zero. The decision
problem for arbitrary primitive graph pairs remains open
in the senses specified in the preceding sections.

## 追加锚（本行以下为增补区）

## 156. Tight word counts with a uniform exponential prefactor

Keep the literal nine-letter reversible assignment game of Theorem 152.1, including the closed guards, all legal Bob edges and the free terminal minimum. Write $T_n$ for the number of words preserving the mean from some starting point and $\Lambda=1+8/\sqrt3$ for the closed-endpoint growth factor of §154.

**Lemma 156.1 (Uniform tight word count).** There is a constant $K<\infty$ such that $T_n\le K\Lambda^n$ for every $n\ge1$.

For the one-coordinate orbit with the duplicated zero endpoint, let $D$ be its adjacency and $s_m(j)$ its number of walks of length $m$ from state $j$. The constant function obeys $D\mathbf1=2\mathbf1+d$, where $d$ is one on the two neighbors of the duplicated zero and zero elsewhere. Use the positive summable function $f$ in §154, with value one at each copy of zero and $2(1/\sqrt3)^{|j|}$ at index $j\ne0$. It satisfies $Df=\lambda f$ with $\lambda=4/\sqrt3$ and $d\le f$. Iterating the identity for the constant function gives
$$
s_m(j)\le 2^m+f(j)\frac{\lambda^m-2^m}{\lambda-2}
\le 2^m+(\lambda-2)^{-1}f(j)\lambda^m.
$$
For an ordinary orbit each step has two choices, so the same bound holds there with $f=0$.

For words of length at most $n$, choose one representative of each open interval and every singleton cut from the one-coordinate partition in §154. The representatives of open intervals may be taken outside the countable orbit of zero. Those intervals have the same guard menu for each prefix of length at most $n$ because such a prefix moves by a multiple of $\theta$ modulo one with index between $-n$ and $n$. The singletons are indexed by distinct integer translates of zero, with two literal endpoints at index zero. Hence the number $M_n$ of representatives is $O(n)$, while the sum of their assigned values of $f$ is at most the finite sum over the whole duplicated line.

For a pair of representative coordinates, a tight word is an interleaving of one-coordinate moves and idle letters. With $c=(\lambda-2)^{-1}$, the multinomial sum of the two bounds for the coordinate walk counts is at most
$$
5^n+c(f(j)+f(k))(3+\lambda)^n+c^2 f(j)f(k)\Lambda^n.
$$
Sum over the pairs of representatives. The first two terms give $O(n^2 5^n+n(3+\lambda)^n)$ and the third gives $O(\Lambda^n)$. Since $\lambda>2$, both exponential rates in the first two terms are strictly below $\Lambda$, and all three are bounded by a constant times $\Lambda^n$. This bounds the union of tight languages and proves the claim. $\square$

## 157. A quantitative finite-temperature bound on the same graph

**Lemma 157.1 (An algebraic lower bound on positive word loss).** In the notation of §154 let $\ell(w)$ be the smallest loss of the row mean over centered initial rows with spread at most $4$. For the literal matrices of §152 and any word $w$ of length $n\ge1$, either $\ell(w)=0$ or $\ell(w)\ge1/(2100n)$.

Use uncentered representatives $(0,x,y)$ with $|x|,|y|,|x-y|\le4$. Every literal matrix entry has modulus less than $2$, and three times that entry has integer coefficients in $1,\sqrt2$ of magnitudes at most $7,2$. These bounds follow by inserting each of $\theta,\theta-1,-\theta,1-\theta$ in the matrices of Theorem 152.1. Applying any letter and centering preserves the spread body, since in any two columns one can compare with a minimizing row in either column. The row mean is nonincreasing because the diagonal candidates already sum to the old mean times three.

For a fixed word, let $m_{ij}$ be its min-plus matrix. Each $m_{ij}$ is a minimizing path sum, hence $3m_{ij}$ has integer coefficients bounded by $7n,2n$. The mean loss is the piecewise affine function
$$
L_w(x,y)=\frac{x+y-\sum_j\min(m_{0j},x+m_{1j},y+m_{2j})}{3}.
$$
For a choice of minimizing entry in each column, its cell in the spread body is a closed bounded polygon, possibly of lower dimension. Its boundary normals, up to sign, are $(1,0),(0,1),(1,-1)$. The boundary constants multiplied by three have coefficient bounds $14n,4n$, including the fixed spread lines. At a vertex take two independent active normals. Their determinant is $\pm1$, so the coordinates $3x,3y$ have integer coefficient bounds $28n,8n$. Every nonempty cell has a vertex, and at one of these vertices the global minimum of $L_w$ is attained. The coefficients of $9L_w$ there have magnitudes at most
$$
56n+3(7n+28n)=161n,\qquad 16n+3(2n+8n)=46n .
$$
If $L_w>0$, the nonzero integer field norm of $9L_w$ has modulus at least one. Its conjugate has modulus at most $(161+46\sqrt2)n<230n$, using $\sqrt2<3/2$. Thus $L_w>1/(2070n)\ge1/(2100n)$. Closed cells retain the ties throughout. $\square$

**Theorem 157.2 (Approach to the closed-endpoint pressure).** For the pressure $P(\beta)$ of the literal offline score in §154, there is a constant $K$ as in Lemma 156.1 such that, for $\beta\ge0$ and $n\ge1$,
$$
0\le P(\beta)-\log\Lambda
\le\frac1n\log\left[K+\left(\frac9\Lambda\right)^n e^{-\beta/(2100n)}\right].
$$
In particular $P(\beta)-\log\Lambda=O(\beta^{-1/2})$ as $\beta\to\infty$.

For any word, $\ell(w)=0$ precisely when it is tight from a start in the guard square. Indeed individual step losses are nonnegative, and equality for the first letter requires the start to be in that square. The spread body is invariant, so $\ell(uv)\ge\ell(u)+\ell(v)$. The partition function $Q_n(\beta)=\sum_{|w|=n}e^{-\beta\ell(w)}$ is submultiplicative. Nonexpansiveness in the sup norm and the bounded difference between mean and terminal minimum compare $Q_n$ and the actual zero-start partition function within a factor $e^{8\beta}$, as in §154. Their pressures agree, so $P(\beta)\le n^{-1}\log Q_n(\beta)$. By Lemmas 156.1 and 157.1, $Q_n(\beta)\le K\Lambda^n+9^n e^{-\beta/(2100n)}$. The lower bound $P(\beta)\ge\log\Lambda$ follows from the tight physical zero start words of §154, with terminal scores at least $-2/3$. Taking $n=\lfloor\sqrt{\beta/(4200\log(9/\Lambda))}\rfloor$ for sufficiently large $\beta$ makes the second term in brackets at most $e^{-n\log(9/\Lambda)}$. This proves the modulus. $\square$

These estimates concern the graph constructed for the offline objective of Meyerovitch and Young, arXiv:2603.21449v1, §4 (6) and Question 6.1. An independent Codex CLI proof supplied the finite-cell number-field gap and its pressure application. The unimodular cell calculation gives the displayed coefficient, while summing the decaying positive eigenfunction over all effective starts yields the uniform prefactor. A matching finite-temperature lower rate and the general Q6.1 questions remain open.

## 追加锚（本行以下为增补区）

## 158. A physical Pell edge and an elementary spectral gap

Retain the literal nine-letter game, matrices and offline recurrence
(152.1), with the prescribed all-zero endpoint row, all legal Bob edges
and the free terminal minimum. The baseline for this append is
Theory `40c1cf250875dcfee55af10d6f5efa6c0ee02cfd`, §§152–157.
Write $\theta=\sqrt2-1$, $\lambda=4/\sqrt3$,
$\Lambda=1+2\lambda$ and $g=\lambda-2>0$.

**Lemma 158.1 (A genuine lossy edge between tight states).** For odd
$n\ge3$, write
$$
(1+\sqrt2)^n=a_n+b_n\sqrt2,\qquad
\varepsilon_n=\theta^n,\qquad k=b_n-1.
$$
At the tight-orbit phase $(x,y)=(\{k\theta\},0)$, the actual letter
$X_\theta$ sends the projective row to $(1,0)$ and decreases its mean
by exactly $\varepsilon_n/3$.

Proof. Conjugation gives
$b_n\theta=a_n-b_n+\varepsilon_n$, so
$$
k\theta=(a_n-b_n-1)+(1-\theta+\varepsilon_n),\qquad
x=1-\theta+\varepsilon_n\in(1-\theta,1).
$$
Represent the incoming row as $A=(c,c+x,c)$. In the literal matrix
for $X_\theta$, before its column shifts, the three column minima
are $c,c+1-\theta,c$. In particular, column 1 is minimized from
row 0, strictly below its diagonal candidate $c+x$; the diagonal
candidates in columns 0 and 2 still minimize. Including the shifts
$(-\theta,2\theta,-\theta)/3$ yields exactly
$$
A'=(c-\theta/3,\ c+1-\theta/3,\ c-\theta/3),\qquad
\mu(A')-\mu(A)=-\varepsilon_n/3.
$$
These are minima over every legal Bob predecessor, so this is an
edge of the original offline dynamics. Its source violates the
tight guard $x\le1-\theta$ for $X_\theta$. $\square$

Use the duplicated line $D$ of §154, with vertices
$(\mathbb Z\setminus\{0\})\cup\{0_0,0_1\}$, whose phases are
$\{j\theta\}$ at $j\ne0$ and the literal phases 0 and 1 at
$0_0,0_1$. Thus Lemma 158.1 supplies an additional directed edge
$$
i=(k,0_0)\longrightarrow j=(0_1,0_0)
$$
within the same physical state space $D\times D$.

**Lemma 158.2 (Spectral gap).** For the tight adjacency
$B=I+A_D\otimes I+I\otimes A_D$, let
$F=(f\otimes f)/6$, where $f(0_0)=f(0_1)=1$ and
$f(j)=2(1/\sqrt3)^{|j|}$ for $j\ne0$, as in §154. Then
$\|F\|_2=1$, $BF=\Lambda F$, and
$$
B|_{F^\perp}\le(\Lambda-g)I.
$$

Proof. Consider the codimension-one subspace
$H=\{v:v(0_0)+v(0_1)=0\}$ of $\ell^2(D)$. In its quadratic
form all couplings from the duplicated zeros to $-1$ and $1$
cancel. The two remaining half-line forms are at most
$2\|v\|_2^2$, by $2\operatorname{Re}(\overline a b)
\le |a|^2+|b|^2$. If some $v\perp f$ had Rayleigh quotient
greater than 2, every nonzero vector in $\operatorname{span}\{f,v\}$
would have quotient greater than 2, since $A_Df=\lambda f$ and
the cross terms vanish. This two-dimensional space intersects
$H$ nontrivially, a contradiction. Hence $A_D|_{f^\perp}\le2I$.
Splitting each tensor factor into $\operatorname{span}\{f\}$ and
$f^\perp$ bounds the top spectrum off $F$ by
$1+\lambda+2=\Lambda-g$. Finally,
$$
\|f\|_2^2=2+8\sum_{m\ge1}3^{-m}=6.
$$
This proves the normalization and the gap. $\square$

## 159. Strict finite-temperature excess from the all-zero start

**Theorem 159.1 (A stretched-exponential lower bound).** For the
pressure $P(\beta)$ of §§154 and 157 on this same literal game,
$$
P(\beta)>\log\Lambda\quad(0\le\beta<\infty).
$$
There are constants $c,C>0$, independent of $\beta$, such that
$$
P(\beta)-\log\Lambda\ge c\exp(-C\sqrt\beta)
\qquad(\beta\ge1).
\tag{159.1}
$$

Proof. Fix an odd $n\ge3$ and the vertices $i,j$ of §158. Put
$w=\exp(-\beta\varepsilon_n/3)$ and use row adjacency
$$
\mathcal A=B+w e_i e_j^*.
$$
All edges of $B$ preserve the mean; the added edge has exactly
the loss of Lemma 158.1. The selected transitions remain
deterministic as labelled physical transitions: at $i$, the new
letter $X_\theta$ is absent from the tight menu. Consequently,
distinct paths from the fixed start $s=(0_0,0_0)$ give distinct
Alice words, even when their endpoints coincide. Projective
updates are unaffected by the accumulated additive mean.

For $t>\Lambda=\|B\|$, write $R(t)=(tI-B)^{-1}$. Lemma 158.2
and the orthogonal projection onto $F$ give
$$
R(t)_{j,i}=\frac{\alpha}{t-\Lambda}+E_{j,i}(t),\qquad
|E_{j,i}(t)|\le\frac1g,\qquad
\alpha=F_iF_j=\frac{3^{-k/2}}{18}.
$$
Choose
$$
q=2+g^{-1},\qquad \delta=\frac{w\alpha}{q},\qquad
t=\Lambda+\delta,\qquad u=R(t)e_i.
$$
The convergent Neumann series for $R(t)$ and connectivity of
the tight graph show that $u$ is strictly positive everywhere.
It belongs to $\ell^2$, hence is bounded. Moreover,
$$
wu_j\ge q-w/g\ge2,\qquad
(\mathcal A-tI)u=(wu_j-1)e_i\ge0.
$$
Positivity therefore gives, pointwise for every $N$,
$$
\mathcal A^N\mathbf1\ge
\frac{\mathcal A^Nu}{\|u\|_\infty}\ge
\frac{t^Nu}{\|u\|_\infty}.
$$
Every selected path stays in the closed guard square. A path
using the additional edge $m$ times has mean
$-m\varepsilon_n/3$, starting from the actual zero row. Its
free terminal minimum is the mean minus $(x+y)/3$, and so is
at least that mean minus $2/3$. Summing its actual offline
weight over the distinct words yields
$$
Z_N(\beta)\ge e^{-2\beta/3}
(\mathcal A^N\mathbf1)_s
\ge e^{-2\beta/3}\frac{u_s}{\|u\|_\infty}t^N.
$$
The pressure limit established in §154 now gives
$P(\beta)\ge\log(\Lambda+\delta)>\log\Lambda$.
At $\beta=0$, the same estimate applies and also
$P(0)=\log9$. No start optimization or terminal constraint
has been introduced.

For $\beta\ge1$, take the least odd $n\ge3$ with
$b_n\ge\sqrt\beta$. Since $b_3=5$ and successive odd-index
ratios are less than 6,
$$
\sqrt\beta\le b_n\le6\sqrt\beta,\qquad
\varepsilon_n=\frac{1+\theta^{2n}}{2\sqrt2\,b_n}
\le\frac{1+\theta^6}{2\sqrt2\,b_n}.
$$
Thus $k\le6\sqrt\beta$ and
$\beta\varepsilon_n\le C_0\sqrt\beta$. It follows that
$$
\delta=\frac1{18q}
\exp\!\left(-\frac{\log3}{2}k
-\frac{\beta\varepsilon_n}{3}\right)
\ge c_0 e^{-C\sqrt\beta}.
$$
Since $0<\delta<1$,
$\log(\Lambda+\delta)-\log\Lambda\ge\delta/(\Lambda+1)$,
proving (159.1). $\square$

**Sources and scope.** Tom Meyerovitch and Aidan Young,
*Rationality and computability of the covering radius for sofic
shifts*, [arXiv:2603.21449v1](https://arxiv.org/abs/2603.21449v1),
§4 [equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)
and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1),
provide the original offline objective. The matrices, tight graph,
positive eigenfunction, pressure existence and intercept are inherited
from §§152–155; the uniform tight count and
$O(\beta^{-1/2})$ upper estimate are inherited from §§156–157.
The present additions are the physical Pell edge, the elementary gap
argument and the positive resolvent subeigenvector giving (159.1).
A Codex CLI review checked the pinned §§152–157,
and exact arithmetic in
$\mathbb Q(\sqrt2)$ independently reproduced all eight supplied
cases $n=3,5,\ldots,17$, including every column minimum and the
mean loss. The edge ends at the literal endpoint 1 under the
original letter; no reset operation is added. The lower rate and
the preceding upper rate leave a gap. Neither a matching upper
bound nor a resolution of Question 6.1 for arbitrary primitive
graph pairs is asserted.

## 追加锚（本行以下为增补区）

## 160. Exact Pell concatenation loss and closed phase repetitions

Retain the literal matrices and full offline recurrence of §§152–159,
including merged Theory [#631](https://github.com/the-omega-institute/trureturing-source-theories/pull/631).
Write $F=\mathbb Q(\sqrt2)$ with its positive real embedding and
$\theta=\sqrt2-1$. All letter costs remain in $F$. For the original
min-plus word map $T_w$, put
$$
L_w(A)=\mu(A)-\mu(T_w(A)),\qquad
\ell(w)=\min_{A\in\mathcal B_4}L_w(A),\qquad
\mathcal B_4=\{A\in\mathbb R^3:\mu(A)=0,\ \max A-\min A\le4\}.
$$
Thus $\ell$ has exactly the real initial-row minimization of §157;
the physical score still starts from $A=0$ and takes the free terminal
minimum. The integer $K$ below is a Pell index, not the payoff field.

**Theorem 160.1 (A range bound for the full three-state game).**
For any nonempty word $w=X_{\delta_1}\cdots X_{\delta_N}$, let
$s_0=0$, $s_t=\sum_{j=1}^t\delta_j$, and
$R=\max_{0\le t\le N}s_t-\min_{0\le t\le N}s_t$.
For every initial row $A\in\mathbb R^3$,
$$
L_w(A)\ge\frac{(R-1)_+}{3},\qquad
\ell(w)\ge\frac{(R-1)_+}{3}.
\tag{160.1}
$$

Proof. Start a comparison row $C$ at exactly $A$. In each letter keep
all transitions within $\{0,1\}$ and only the diagonal at state 2.
These restricted path families give
$T_w(A)_j\le C_{N,j}$ in every column. Consequently
$L_w(A)\ge\mu(C_0)-\mu(C_N)$, independently of the second projective
coordinate and of any spread restriction.

For a comparison step write $x=C_1-C_0$,
$a=\max(0,-\delta)$, $b=\min(1,1-\delta)$,
$p=(a-x)_+$ and $q=(x-b)_+$. The literal matrix gives
$$
C'=(C_0-\delta/3-p,\ C_1+2\delta/3-q,\ C_2-\delta/3),
$$
so
$$
\mu(C)-\mu(C')=\frac{\operatorname{dist}(x,[a,b])}{3},
\qquad x'=\operatorname{clip}(x,[a,b])+\delta.
$$
In particular the third candidate is its diagonal even when state 2
would improve the actual first two columns. Put $z_t=x_t-s_t$.
Then
$$
z_t=\operatorname{proj}_{I_t}(z_{t-1}),\qquad
I_t=[\max(-s_{t-1},-s_t),\ \min(1-s_{t-1},1-s_t)],
$$
and
$$
\mu(C_0)-\mu(C_N)=\frac13\sum_{t=1}^N|z_t-z_{t-1}|.
$$
Every $I_t$ is nonempty since $|\delta_t|<1$. For each prefix index
$i$, choose an adjacent $t\in\{i,i+1\}\cap\{1,\ldots,N\}$.
Then $z_t\in[-s_i,1-s_i]$. Choose such indices $t_-,t_+$ for
the minimum and maximum prefix levels. If $R>1$, these indices are
distinct and
$$
z_{t_-}-z_{t_+}\ge-\min_i s_i-(1-\max_i s_i)=R-1.
$$
Total variation proves (160.1); for $R\le1$, nonnegative mean loss
suffices. All comparisons are between offline path minima, with every
physical Bob edge retained in $T_w$. $\square$

**Theorem 160.2 (Optimal Pell loss and exact repeated endpoints).**
For odd $n\ge3$, set
$$
(1+\sqrt2)^n=a_n+b_n\sqrt2,\qquad K=b_n,\qquad
\varepsilon_n=\theta^n=K\sqrt2-a_n>0.
$$
Let $u_n$ consist of $K-1$ tight forward rotation letters from zero:
choose $\delta_t=\theta$ when $s_{t-1}+\theta<1$, and
$\delta_t=\theta-1$ otherwise. Put
$$
v=X_\theta,\qquad w_n=u_nv,\qquad
c_n=w_nX_{\theta-1}X_{-\theta}.
$$
Then
$$
\ell(u_n)=\ell(v)=0,\qquad
\ell(w_n)=\ell(c_n)=\frac{\varepsilon_n}{3}>0.
\tag{160.2}
$$
The original all-zero row attains these minima. More precisely,
$$
T_{w_n}(0)=\left(-\frac{1+\varepsilon_n}{3},
\frac{2-\varepsilon_n}{3},-\frac{1+\varepsilon_n}{3}\right),
\tag{160.3}
$$
and for every integer $m\ge1$,
$$
T_{c_n^m}(0)=-\frac{m\varepsilon_n}{3}(1,1,1),\qquad
W(c_n^m)=-\frac{m\varepsilon_n}{3},\qquad
\ell(c_n^m)=\frac{m\varepsilon_n}{3}.
\tag{160.4}
$$

Proof. Pell conjugation gives
$K\theta=a_n-K+\varepsilon_n$, with
$0<\varepsilon_n<\theta$. Therefore
$$
s_t=\{t\theta\}\in[0,1)\quad(0\le t<K),\qquad
s_{K-1}=1-\theta+\varepsilon_n,\qquad s_K=1+\varepsilon_n.
$$
The prefix range is exactly $1+\varepsilon_n$, so (160.1) gives
$L_{w_n}(A)\ge\varepsilon_n/3$ for every starting row.
Equivalently, its comparison row has $z_1\ge0$ and
$z_K\le-\varepsilon_n$. From zero, every step of $u_n$ is tight
under (152.2), and the genuine final edge of Lemma 158.1 gives
(160.3), of mean $-\varepsilon_n/3$ and phase $(1,0)$.
This proves equality for $w_n$. Each factor $u_n,v$ separately
preserves the mean from zero, proving its zero minimum.

The two original connector letters move
$(1,0)\to(\theta,0)\to(0,0)$ under the closed guards and preserve
the mean. Thus $T_{c_n}(0)=-(\varepsilon_n/3)(1,1,1)$.
Additive homogeneity proves the endpoint and score formulas in
(160.4). For an arbitrary starting row, each occurrence of $w_n$
loses at least $\varepsilon_n/3$ by (160.1), while every connector
step has nonnegative loss. This proves the matching lower bound
for $c_n^m$, attained from zero. Finally
$$
\varepsilon_n=\frac1{a_n+\sqrt2K}\longrightarrow0.
$$
Hence these closed phase blocks have strictly positive exact losses
tending to zero. Repetition returns the phase to zero while retaining
the accumulated negative scalar score. $\square$

**Sources and scope.** The independent native worker's
`../q61/proof.txt` supplied the physical upper bound and compactness
positivity; Lemma 158.1 supplies the literal attaining edge. The
comparison argument above sharpens these to the exact full-game
minimum. Tom Meyerovitch and Aidan Young,
*Rationality and computability of the covering radius for sofic
shifts*, [arXiv:2603.21449v1](https://arxiv.org/abs/2603.21449v1),
§4 [equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) and
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1),
provide the external offline objective and general question.
All zero-start finite-word endpoint costs and displayed Pell losses lie in $F$;
the spectral constants involving $\sqrt3$ in §§154,158–159 do not
enlarge the payoff field. This appendix gives no improved pressure
modulus. The arbitrary-graph field-membership question remains open.

## 追加锚（本行以下为增补区）

## 161. Full-alphabet assignment identity and the arithmetic gap

Retain the literal nine-letter game, all three Bob predecessors, the closed
guards and the offline recurrence of §§152–160, at Theory pin
`3b87b440ca7d4f71bff13f9909fd0ad2570d1bee`,
*MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_II*.
Put (F=mathbb Q(sqrt2)), (	heta=sqrt2-1), and
(mathcal D={	heta,	heta-1,-	heta,1-	heta}).  For
(a=( -delta)_+) and (b=min(1,1-delta)), the four (X)-matrices are

$$
M_X(delta)=
\begin{pmatrix}0&b&1\\-a&0&1\\0&1&0\end{pmatrix}
 +\begin{pmatrix}-delta/3&2delta/3&-delta/3\
-delta/3&2delta/3&-delta/3\\-delta/3&2delta/3&-delta/3
\end{pmatrix},
$$

where the second matrix is the displayed column shift; (M_Y(delta)) is
obtained by exchanging Bob states (1,2), and
(M_I=left(\begin{smallmatrix}0&1&1\\0&0&1\\0&1&0\end{smallmatrix}\right)).
Products are min-plus products.  For a word (w), write
(T_w(A)=A M_w), (mu(A)=(A_0+A_1+A_2)/3),

$$
L_w(A)=mu(A)-mu(T_w(A)),qquad
\ell(w)=\min_{\substack{\mu(A)=0\\\max A-\min A\le4}}L_w(A).
$$

The physical score remains (W(w)=min_jT_w(0)_j): the initial row is the
actual zero row and the terminal minimum is free.  Translation of a row does
not change (L_w).

**Theorem 161.1 (six-assignment identity).**  For every nonempty word over
the full nine-letter alphabet, let

$$
p(w)=\min_{\pi\in S_3}\sum_{j=0}^2M_w(\pi(j),j).
$$

Then

$$
\boxed{\ \ell(w)=-p(w)/3\ },
\tag{161.1}
$$

and the minimum is attained by a centered row in (F^3) of spread at most
one.  This is a finite-word identity, not an infinite-horizon algorithm.

**Proof.** For every row (A) and permutation (pi), summing one candidate
in each column gives

$$
\sum_jT_w(A)_j\le\sum_iA_i+\sum_jM_w(\pi(j),j),
$$

so (L_w(A)ge-p(w)/3).  Fix a minimizing (pi).  The inequalities

$$
A_{\pi(j)}-A_i\le M_w(i,j)-M_w(\pi(j),j)qquad(i,j=0,1,2)
\tag{161.2}
$$

are feasible: a negative directed cycle would replace the assigned rows on
its columns and produce a cheaper permutation.  Deleting cycles reduces every
cycle to a simple one, so shortest-path distances from a zero source satisfy
(161.2).  They lie in (F), every assigned candidate wins (ties allowed), and
the preceding inequality is an equality.  For each column the difference of
any two entries of (M_w) is at most one: this holds for one letter because
the column shift cancels, and induction through min-plus multiplication keeps
it true.  Hence a row satisfying (161.2) whose coordinate exceeds the minimum
by more than one could win no assigned column.  The attaining row therefore
has spread at most one; centering it proves (161.1) in the permitted set.
\(□\)

The exact field arithmetic also gives a uniform positive-word gap.  Directly
expanding the nine literal letters shows that every (3M_w(i,j)) has integer
coefficients bounded by (7n,2n) for (|w|=n).  Thus, whenever
(ell(w)>0),

$$
9\ell(w)=r+s\sqrt2\ne0,qquad |r|\le21n,quad |s|\le6n.
$$

Its conjugate has modulus (<(21+6sqrt2)n<30n).  The nonzero integer norm
therefore gives the replay-certified constant

$$
\boxed{\ \ell(w)>\frac1{270n}\quad(\ell(w)>0).\ }
\tag{161.3}
$$

Consequently the unchanged tight-word count (K\Lambda^n) from §156 gives,
for the pressure of §§154 and 157 and every (n\ge1,

$$
0\le P(\beta)-\log\Lambda
\le\frac1n\log\!\left[K+\left(\frac9\Lambda\right)^n
e^{-\beta/(270n)}\right],qquad \Lambda=1+\frac8{\sqrt3}.
\tag{161.4}
$$

This uses the original zero start and free terminal minimum.  It is only a
finite-word arithmetic refinement; no pressure exponent is asserted.

## 162. Closed interval selection and the exact low-loss threshold

For (w=X_{\delta_1}\cdots X_{\delta_N}), put
(s_0=0), (s_t=sum_{jle t}\delta_j), and use the closed guard intervals

$$
I_0=[0,1],qquad
I_t=[\max(-s_{t-1},-s_t),\ \min(1-s_{t-1},1-s_t)]quad(1\le t\le N).
\tag{162.1}
$$

Define

$$
V(w)=\min_{z_0\in I_0,\ z_t\in I_t}
\sum_{t=1}^N|z_t-z_{t-1}|.
\tag{162.2}
$$

The intervals are nonempty because every (|\delta_t|<1).  Starting with
(J_0=I_0,v_0=0), write (I_t=[l,u]), (J_{t-1}=[L,U]), and update

$$
\begin{array}{c|c|c}
\text{condition}&J_t&v_t\\ \hline
l>U&\{l\}&v_{t-1}+l-U\\
u<L&\{u\}&v_{t-1}+L-u\\
\text{otherwise}&I_t\cap J_{t-1}&v_{t-1}.
\end{array}
\tag{162.3}
$$

Then (V(w)=v_N), and a minimizing (z_0) is recovered by choosing an
endpoint in (J_N) and projecting backwards through the stored intervals.
All endpoints and values lie in (F).  This is the exact linear-time
selection rule, with no open-endpoint convention.

**Theorem 162.1 (low-loss identity).**  For every such (X)-word,

$$
\ell(w)\ge V(w)/3,qquad
V(w)\le1\Longrightarrow\ell(w)=V(w)/3.
\tag{162.4}
$$

More generally equality holds whenever a minimizing projected chain has total
upward correction
(U=\sum_t(z_t-z_{t-1})_+\le1).  Hence, for (0\le\eta\le1/3),

$$
\ell(w)\le\eta\quad\Longleftrightarrow\quad V(w)\le3\eta.
\tag{162.5}
$$

**Proof.** Retain only the legal edges inside Bob states (0,1), together
with the diagonal edge at state (2).  This restricted computation is a
componentwise upper bound for the full min-plus product.  With
(x=C_1-C_0), (a=(-\delta)_+), (b=min(1,1-\delta)),
(p=(a-x)_+), and (q=(x-b)_+), its exact update is

$$
C'=\bigl(C_0-\delta/3-p,\ C_1+2\delta/3-q,\ C_2-\delta/3\bigr),quad
x'=\operatorname{clip}_{[a,b]}(x)+\delta,quad
\mu(C)-\mu(C')=(p+q)/3.
\tag{162.6}
$$

Subtracting (s_t) turns this into projection onto (162.1), so every full
trajectory loses at least (V/3).  Conversely choose a minimizing chain,
start the actual row at ((0,z_0,0)), and write (y=C_2-C_0).  As long as
(0\le y\le1), the minima over **all three** Bob predecessors are

$$
\min(0,x-a,y)=-p,quad
\min(b,x,y+1)=x-q,quad
\min(1,x+1,y)=y.
\tag{162.7}
$$

Thus (162.6) is the full physical update, (y) increases by (p), and the
closed guards give (x_t=s_t+z_t\in[0,1]).  If (U\le1), induction keeps
(y_t=\sum_{j\le t}p_j\in[0,1]), so the actual loss is (V/3).  Centering
((0,z_0,0)) gives a permitted row of spread at most one and does not change
the loss.  The projection dynamic program above is the standard identity
(C_t(z)=v_t+\operatorname{dist}(z,J_t)); the interval projection inequality
proves it inductively and proves that the reconstructed chain attains (V).
All inequalities are closed, including (U=1). $\square$

The minimization in (ell) is auxiliary.  In the pressure,
(W(w)=\min_jT_w(0)_j) still starts at the actual zero row and keeps the free
terminal minimum; it is not replaced by the (z_0) selected above.

## 163. Two tight blocks and the closed-guard concatenation formula

For an (X)-word (u), call it tight if some (x_0) satisfies the closed
guards (0\le x_0+s_t\le1) at every prefix (the second coordinate may be any
point of ([0,1])).  Equivalently, with
(R(u)=\max_t s_t-\min_t s_t), including (s_0),

$$
R(u)\le1,qquad
J_u=[-\min_t s_t,\ 1-\max_t s_t]\ne\varnothing.
\tag{163.1}
$$

**Theorem 163.1 (two-tight-block formula).**  If (u) and (v) are any two
individually tight (X)-words and (R=R(uv)), then

$$
\boxed{\ \ell(uv)=\frac{(R-1)_+}{3}\ }.
\tag{163.2}
$$

No endpoint bit, reset, or intermediate optimized row is inserted.

**Proof.** The interval intersection for the first block is (J_u); for the
second it is

$$
J_v=[-\min(s_{|u|}+\text{prefix}(v)),\ 1-\max(s_{|u|}+\text{prefix}(v))].
$$

Their distance is ((R-1)_+).  Choose the initial point of (J_u) nearest
to (J_v).  It stays fixed through (u), and projection through (v) moves
monotonically to the nearest point of (J_v), so (V(uv)=\operatorname{dist}
(J_u,J_v)=(R-1)_+).  Since the two ranges have length at most one and share
the join level, (V(uv)\le1); Theorem 162.1 gives (163.2).  Conversely any
scalar path satisfying the closed guards must visit the two extremal prefix
levels, so its variation is at least (R-1). $\square$

## 164. Exact third-state onset in a ten-letter return word

The physical return mechanism behind the witness is also exact.  For odd
(n\ge3), write ((1+\sqrt2)^n=a+K\sqrt2),
(\varepsilon=\theta^n=K\sqrt2-a>0).  Let (w_n) be the inherited
(K)-letter forward rotation word (first (K-1) tight increments, then
(X_\theta)), let (operatorname{inv}(w_n)) reverse the letters and negate
their increments, and put (h_n=w_n\operatorname{inv}(w_n)).  For every
(m\ge1) with (m\varepsilon\le1), the full physical product gives

$$
V(h_n^m)=2m\varepsilon,quad \ell(h_n^m)=2m\varepsilon/3,quad
T_{h_n^m}(0)=(-m\varepsilon,-m\varepsilon,0),quad
W(h_n^m)=-m\varepsilon.
\tag{164.1}
$$

The nominal displacement is zero and the nominal prefix range is
(1+\varepsilon), independently of (m).  The inverse of the (mK)-letter
forward (Y)-rotation from phase ((0,m\varepsilon)) follows the same closed
guards back to ((0,0)), preserving the mean.  Therefore this is a literal
connector, not a scalar reset; appending it produces a closed phase with loss
(2m\varepsilon/3) and the same accumulated zero-start score.

Here is the finite witness where the third state first changes the scalar
answer.  Set

$$
\varepsilon=5\sqrt2-7=5\theta-2,quad
w=X_\theta X_\theta X_{\theta-1}X_\theta X_\theta,quad
r=X_{-\theta}X_{-\theta}X_{1-\theta}X_{-\theta}X_{-\theta},quad h=wr.
$$

**Theorem 164.1 (third-state onset).** For every integer (m\ge1), the
full min-plus product over all three Bob predecessors is

$$
M_{h^m}=\begin{pmatrix}
-m\varepsilon&-m\varepsilon&1-(m-1)\varepsilon\\
-m\varepsilon&-m\varepsilon&1-(m-1)\varepsilon\\
-m\varepsilon&-m\varepsilon&\min(0,1-(m-1)\varepsilon)
\end{pmatrix},
\tag{164.2}
$$

and

$$
\ell(h^m)=\frac{2m\varepsilon+((m-1)\varepsilon-1)_+}{3},qquad
V(h^m)=2m\varepsilon,qquad W(h^m)=-m\varepsilon.
\tag{164.3}
$$

The original zero row attains the displayed mean loss, with projective phase
((0,\min(m\varepsilon,1+\varepsilon))).  The positive third-state term in
(164.3) begins exactly at (m=16).

**Proof.** Literal five-letter multiplication gives

$$
3M_w=\begin{pmatrix}-1-\varepsilon&2-\varepsilon&2-\varepsilon\\
-1-\varepsilon&2-\varepsilon&2-\varepsilon\\
-1-\varepsilon&2-\varepsilon&-1-\varepsilon\end{pmatrix},quad
3M_r=\begin{pmatrix}1-2\varepsilon&1-2\varepsilon&4+\varepsilon\\
-2-2\varepsilon&-2-2\varepsilon&2-\theta\\
1-2\varepsilon&1-2\varepsilon&1+\varepsilon\end{pmatrix}.
$$

Multiplying these matrices, the first two columns are (-\varepsilon) in
every row.  In the third column the first two rows compare
(3,4-\theta-\varepsilon,3), while the last compares
(3,4-\theta-\varepsilon,0); since
(4-\theta-\varepsilon=6(1-\theta)>3),

$$
M_h=\begin{pmatrix}-\varepsilon&-\varepsilon&1\\
-\varepsilon&-\varepsilon&1\\
-\varepsilon&-\varepsilon&0\end{pmatrix}.
\tag{164.4}
$$

Multiplication of (164.2) by (164.4) proves (164.2) by induction.  Its least
assignment cost is
(-2m\varepsilon+\min(0,1-(m-1)\varepsilon)), so Theorem 161.1 gives the
formula for (ell); taking column minima at the actual zero row gives the
phase and (W).  The interval projection through the peak and return gives
(V(h^m)=2m\varepsilon) for every (m), while the extra term is precisely a
path using Bob state (2) in (164.4).  Finally

$$
14\varepsilon<1<15\varepsilon
$$

because (sqrt2<99/70) and (sqrt2>106/75), respectively.  Hence the
positive part first appears at (m-1=15), i.e. (m=16). $\square$

The exact arithmetic replay uses rational pairs (a+b\sqrt2), no
floating point or solver, and retains all three Bob predecessors.  It checks
7,380 full-alphabet assignment words (lengths (1)–(4)), 1,364 scalar
(X)-words (lengths (1)–(5)), 3,364 two-tight-block pairs, independent
all-path samples, Pell returns for (n=3,5,7,9), and (164.2) for (1\le m\le64),
with the first extra loss at (m=16).  These are ordinary exact proofs and
finite replay, not a solution of general Q6.1 and not a claim about the
pressure exponent.  Meyerovitch–Young, *Rationality and computability of the
covering radius for sofic shifts*, arXiv:2603.21449v1, §4(6) and Question 6.1,
remains the source of the original offline problem.

## 追加锚（本行以下为增补区）

## 165. Physical positive-overshoot renewal from the fixed zero row

This appendix continues §§152–164 at Theory pin
`29834186d9cae32dceaccd6dd56838b573cfa09d`. Put
$\theta=\sqrt2-1$, $\tau=1+\sqrt2=\theta^{-1}$,
$r=3^{-1/2}$, $\lambda=4/\sqrt3$, $\Lambda=1+2\lambda$, and
$a=(\log3)/2$. Retain the nine letters $I,X_\delta,Y_\delta$,
$\delta\in\{\theta,\theta-1,-\theta,1-\theta\}$, and the literal matrices
$$
M_{X_\delta}=\begin{pmatrix}0&b_\delta&1\\-a_\delta&0&1\\0&1&0\end{pmatrix}
 +\mathbf1(-\delta,2\delta,-\delta)/3,\qquad
 a_\delta=\max(0,-\delta),\quad b_\delta=\min(1,1-\delta).
$$
Here $Y$ swaps states 1 and 2 in both indices, and
$M_I=\left(\begin{smallmatrix}0&1&1\\0&0&1\\0&1&0\end{smallmatrix}\right)$.
Every Bob edge, including every loop and off-diagonal edge, remains legal:
$$
T_e(A)_j=\min_{i=0,1,2}(A_i+M_e(i,j)),\quad A(\varnothing)=0,
\quad W(w)=\min_jT_w(0)_j,\quad\mu(A)=\tfrac13\sum_jA_j.
\tag{165.1}
$$
Write $P(\beta)$ for the full nine-letter pressure of §154.
The duplicated tight line $D$ has ordinary vertices $k\ne0$ with
$\phi(k)=\{k\theta\}$ and distinct roots $o=0_0,b=0_1$ with phases 0,1.
Each root joins $-1,1$; the remaining line edges are unchanged.
Its row adjacency, also denoted $D$, has $Df=\lambda f$, where
$f(o)=f(b)=1$, $f(k)=2r^{|k|}$ and $\sum_vf(v)^2=6$.

Select paths from $(o,o)$ by keeping every tight letter, including $I$,
and every strict upper crossing by either positive increment
$\delta\in\{\theta,1-\theta\}$ in either coordinate. Lower crossings are
excluded from this Alice language. The physical Bob minimizations are unchanged.
For $A=(c,c+x,c+y)$, $0\le x,y\le1$, $x+\delta>1$, the three
pre-shift column minima for $X_\delta$ are respectively
$$
\min(0,x,y)=0,\quad\min(1-\delta,x,y+1)=1-\delta,
\quad\min(1,x+1,y)=y.
$$
Consequently $T_{X_\delta}(A)=(c-\delta/3,c+1-\delta/3,c+y-\delta/3)$:
its phase is $(1,y)$ and its mean decreases by $(x+\delta-1)/3$.
The $Y$ calculation is symmetric. Tight moves preserve the mean by §152.
Thus every selected trajectory stays in the closed square, with its actual
mean equal to minus the sum of its successive overshoot losses. In particular
$$
W(w)=\mu(T_w(0))-(x+y)/3,\qquad
 e^{-2\beta/3}e^{\beta\mu(T_w(0))}\le e^{\beta W(w)}
 \le e^{\beta\mu(T_w(0))}.
\tag{165.2}
$$
No mean or endpoint row is restarted. Labels determine the physical path
from zero; distinct selected labelled paths give distinct Alice words,
even if two letters have the same output. Let $P_\uparrow(\beta)$ denote
the pressure of this selected language with the same score $W$.

## 166. An exact scalar equation on bounded functions

Define, for finite $\beta\ge0$,
$$
h_\beta(v)=\sum_{\substack{\delta\in\{\theta,1-\theta\}\\\phi(v)+\delta>1}}
 e^{-\beta(\phi(v)+\delta-1)/3},\qquad
h_b=h_\beta(b)=e^{-\beta\theta/3}+e^{-\beta(1-\theta)/3}.
\tag{166.1}
$$
In particular $h_\beta(o)=0$. For $t>\lambda$ put
$$
z(t)=\frac{t-\sqrt{t^2-4}}2,\qquad
S_\beta(z)=\sum_{k\ne0}h_\beta(k)z^{|k|}.
$$
**Theorem 166.1.** There is exactly one $t_\beta>\lambda$ satisfying
$$
\boxed{\ (t-4z(t))\left(1-\frac{h_b}{2t}\right)
 =S_\beta(z(t))+\frac{h_b}2\ },\qquad
P(\beta)\ge P_\uparrow(\beta)=\log(1+2t_\beta).
\tag{166.2}
$$
In particular the selected pressure exists from the specified physical start.

**Proof.** On $\ell^\infty(D)$ the one-coordinate weighted row adjacency is
$A_\beta=D+h_\beta e_b^*$, where $(h_\beta e_b^*u)(v)=h_\beta(v)u(b)$.
This aggregates distinct crossing letters, rather than identifying them.
The function $h_\beta$ is bounded but is not square summable: density of
$\{k\theta\}$ supplies infinitely many terms bounded below for fixed $\beta$.
An $\ell^2$ perturbation theorem for this operator would therefore be invalid.
The identity $D\mathbf1=2\mathbf1+d$, $0\le d\le f$, from §156 yields
$$
\|D^m\|_\infty\le2^m+\frac{\|f\|_\infty}{\lambda-2}\lambda^m.
$$
Hence $R(t)=\sum_{m\ge0}D^m/t^{m+1}$ converges in bounded operator norm.
It is positive. Solving $(t-D)g=e_b$, set $s=g(o)+g(b)$.
The bounded half-line solutions are $g(k)=z^{|k|}s$; the growing solutions
are excluded because $0<z<1$. The root equations give
$(t-4z)s=1$ and $t(g(b)-g(o))=1$. Symmetry of each $D^m$ gives
$$
R(t)_{b,k}=\frac{z^{|k|}}{t-4z}\ (k\ne0),\qquad
R(t)_{b,b}=\frac1{2(t-4z)}+\frac1{2t}.
\tag{166.3}
$$
The positive Neumann series justifies absolute row summation against bounded
$h_\beta$; no square-summability assumption on $h_\beta$ is involved. Thus
$$
(R(t)h_\beta)(b)=\frac{S_\beta(z)+h_b/2}{t-4z}+\frac{h_b}{2t}.
\tag{166.4}
$$
This positive power series in $1/t$ is strictly decreasing from infinity
to zero on $(\lambda,\infty)$: at the left endpoint $z\to r$,
$t-4z\to0$ and $S_\beta(r)>0$. Its unique value 1 is (166.2).
For that $t$, $u=R(t)h_\beta$ is bounded, positive, $u(b)=1$, and
$A_\beta u=tu$. It also has a uniform positive lower bound over $D$.
Indeed, whenever $x>\theta$, the crossing with increment $1-\theta$
has weight at least $e^{-\beta(1-\theta)/3}$. For $0<x\le\theta$,
one tight $\theta$ step reaches such a phase; from $o$ two suffice,
and $b$ already has a crossing. The Neumann series therefore gives
$$
\inf_vu(v)\ge t^{-3}e^{-\beta(1-\theta)/3}>0.
$$
On bounded functions on $D^2$ the selected adjacency is exactly
$B_\beta=I+A_\beta\otimes I+I\otimes A_\beta$.
The bounded function $v(j,k)=u(j)u(k)$ is bounded below by a positive
constant and obeys $B_\beta v=(1+2t)v$. Comparing $\mathbf1$ with
constant multiples of $v$ bounds every row sum of $B_\beta^N$ above and
below by positive constants times $(1+2t)^N$. Equation (165.2) proves
the physical pressure formula. Inclusion of languages proves the inequality.
$\square$

## 167. Exact integer norms, lattice records, and all four source indices

Write $\tau^n=a_n+b_n\sqrt2$ for $n\ge1$; thus $b_n=1,2,5,12,29,\ldots$.
Conjugation and multiplication by $\tau$ give the exact identities
$$
a_n^2-2b_n^2=(-1)^n,\quad b_n\sqrt2-a_n=(-1)^{n+1}\theta^n,
\quad b_n=\frac{\tau^n-(-1)^n\tau^{-n}}{2\sqrt2},\quad
b_{n+1}=a_n+b_n=2b_n+b_{n-1}\quad(b_0=0).
\tag{167.1}
$$
Both integer norm cases $+1$ and $-1$ occur; restricting to positive norm,
or to odd indices, loses every other record. Integer norm zero forces
$p=q=0$ in $p^2-2q^2=0$. All nonzero integer norm cases, including
$|p^2-2q^2|\ge2$, are covered by the following sharper record argument.

**Lemma 167.1.** For integers $p,q$ with $0<q<b_{n+1}$,
$|q\sqrt2-p|\ge\theta^n$, with equality only at $(p,q)=(a_n,b_n)$.

**Proof.** The determinant of $(a_n,b_n),(a_{n+1},b_{n+1})$ is $(-1)^n$,
so write $(p,q)=u(a_n,b_n)+v(a_{n+1},b_{n+1})$ with $u,v\in\mathbb Z$.
An error smaller than $\theta^n$ means $|u-v\theta|<1$.
If $v\ge1$, the upper bound on $q$ forces $u\le-1$; if $v\le-1$,
positivity of $q$ forces $u\ge1$. Each contradicts that inequality.
For $v=0$, $u\ge1$ also contradicts it. Equality implies
$u-v\theta=\pm1$, hence $v=0$, $u=1$, proving the equality assertion.
$\square$ Thus the successive absolute-error record denominators are exactly
$b_n$, with gaps $b_{n+1}-b_n=a_n$ and asymptotic logarithmic spacing
$\log b_{n+1}-\log b_n=\log\tau+O(\tau^{-2n})$.

Put $q_n=(-1)^{n+1}b_n$, $\varepsilon_n=\theta^n$.
For every $n\ge2$, $\{q_n\theta\}=\varepsilon_n<\theta$.
All four candidate ordinary source indices $\pm b_n\pm1$ must be checked:
$$
\begin{array}{c|c|c|c}
\text{source }k&\phi(k)&\text{increment}&\text{output phase; mean loss}\\\hline
q_n-1&1-\theta+\varepsilon_n&\theta&1;\ \varepsilon_n/3\\
q_n+1&\theta+\varepsilon_n&1-\theta&1;\ \varepsilon_n/3\\
-q_n-1&1-\theta-\varepsilon_n&\theta&1-\varepsilon_n;\ 0\\
-q_n+1&\theta-\varepsilon_n&1-\theta&1-\varepsilon_n;\ 0
\end{array}
\tag{167.2}
$$
The first two are genuine upper crossings; the last two nominated letters
are tight. This table applies separately in each coordinate, with the other
coordinate arbitrary. Other menu entries at these vertices remain in
$h_\beta$; none are deleted. The two crossing source distances are
$b_n-1,b_n+1$, in either order. Their exact contribution to $S_\beta(r)$ is
$$
(r^{b_n-1}+r^{b_n+1})e^{-\beta\varepsilon_n/3}
=\lambda e^{-ab_n-\beta\theta^n/3}.
\tag{167.3}
$$
There are two crossing letters per coordinate, thus four in $D^2$;
the four candidate integer indices in (167.2) must not be counted as four
positive overshoots in a single coordinate.

**Lemma 167.2 (Relative suppression of all other crossings).** As $\beta\to\infty$,
$$
S_\beta(r)=(1+o(1))\lambda\mathcal T_\beta,\qquad
\mathcal T_\beta=\sum_{n\ge2}e^{-ab_n-\beta\theta^n/3}.
\tag{167.4}
$$
**Proof.** Parameterize a strict crossing by $\epsilon_q=\{q\theta\}>0$.
Its source is $q-1$ for increment $\theta$ if $\epsilon_q<\theta$,
and $q+1$ for increment $1-\theta$ if $\epsilon_q<1-\theta$.
Ordinary sources with index zero are excluded here and handled by $h_b$;
$q=0$ gives only tight boundary equalities. For $q\ne0$, its ordinary
contribution is at most $\lambda r^{|q|}e^{-\beta\epsilon_q/3}$.
For $b_n\le|q|<b_{n+1}$, Lemma 167.1 gives $\epsilon_q\ge\theta^n$.
Writing $|q|=b_n+j$, the sum with $j\ge M$ is at most
$$
\frac{2\lambda r^M}{1-r}\sum_{n\ge1}e^{-ab_n-\beta\theta^n/3}.
\tag{167.5}
$$
For fixed $M$, the fractional parts at $1\le j<M$ approach the finitely
many nonzero values $\{\pm j\theta\}$ as $n\to\infty$. They are bounded
below uniformly; the wrong sign at $j=0$ has fractional part $1-\theta^n$.
The finitely many remaining denominators have fixed positive fractional
parts. Since $\sum_nr^{b_n}<\infty$, all these non-record terms together
are $O_M(e^{-c_M\beta})$. The $n=1$ contribution is likewise exponential.
Choosing a Pell denominator within a fixed factor of $\sqrt\beta$ gives
$\mathcal T_\beta\ge e^{-C\sqrt\beta}$ for large $\beta$. Divide (167.5)
by $\mathcal T_\beta$, take $\beta\to\infty$, then $M\to\infty$.
Together with (167.3), this proves the relative assertion. $\square$

## 168. Perron normalization and a uniform consecutive-Pell profile

Set $S_\beta=S_\beta(r)$ and $d_\beta=t_\beta-\lambda$.
Dominated convergence gives $S_\beta\to0$ and
$J_\beta=\sum_{k\ne0}|k|h_\beta(k)r^{|k|}\to0$.
For every fixed $t>\lambda$, (166.4) tends to zero; hence $d_\beta\to0$.
Since $z(\lambda)=r$, $z'(\lambda)=-1/2$,
$t-4z(t)=3(t-\lambda)+O((t-\lambda)^2)$.
Also $h_b=o(S_\beta)$ by Lemma 167.2. Equation (166.2) first gives
$d_\beta=O(S_\beta)$, and then
$$
0\le S_\beta-S_\beta(z(t_\beta))
\le(1-z(t_\beta)/r)J_\beta=o(S_\beta).
$$
Thus the exact normalizations, including both coordinates, are
$$
d_\beta=(1+o(1))S_\beta/3,\qquad
P_\uparrow(\beta)-\log\Lambda
=(1+o(1))\frac{2\lambda}{3\Lambda}\mathcal T_\beta.
\tag{168.1}
$$
The one-coordinate residue is $f(b)f(k)/\sum f^2=r^{|k|}/3$.
The factor $\lambda$ comes from both positive increments in (167.3),
and the factor 2 from the two coordinate operators; replacing this by a
single edge with the other coordinate fixed would give a different residue.

**Theorem 168.1 (Uniform relative two-term asymptotic).** Put
$$
L=\log\tau,\quad C_* =\sqrt{\frac{\log3}{3\sqrt2}},\quad
C_u=C_*\cosh(L/2)=C_*\sqrt{\frac{1+\sqrt2}{2}},\quad
D_* =\frac{2\lambda}{3\Lambda},\quad H_\beta=C_*\sqrt\beta,
$$
$$
x_\beta=\log_\tau\sqrt{\frac{2\sqrt2\,\beta}{3a}},\qquad
m_\beta=\lfloor x_\beta\rfloor,\qquad s_\beta=x_\beta-m_\beta.
$$
Then, uniformly in $s_\beta\in[0,1)$, including the switch at $1/2$,
$$
\boxed{\ P_\uparrow(\beta)-\log\Lambda
=(D_*+o(1))\left[e^{-H_\beta\cosh(Ls_\beta)}
+e^{-H_\beta\cosh(L(1-s_\beta))}\right]\ }.
\tag{168.2}
$$
**Proof.** With $A=a/(2\sqrt2)$, the exact exponent is
$$
ab_n+\beta\theta^n/3
=A\tau^n+(\beta/3)\tau^{-n}-A(-1)^n\tau^{-n}
=H_\beta\cosh(L(n-x_\beta))-A(-1)^n\tau^{-n}.
\tag{168.3}
$$
For $n=m_\beta,m_\beta+1$, the last term is uniformly $O(\beta^{-1/2})$,
so each of these two summands has relative error $O(\beta^{-1/2})$.
For every $n\ge2$ its modulus is at most $A\theta^2$.
A nearest integer to $x_\beta$ has distance at most $1/2$;
every excluded integer has distance at least 1. Set
$c_0=\cosh L-\cosh(L/2)>0$, $c_1=\cosh(2L)-\cosh L>0$.
Convexity gives, for integers $j\ge0$, a gap at distance at least $1+j$
of at least $c_0+jc_1$ over the nearest exponent. There are at most two
excluded integers in each such distance band. Their total divided by the
nearest included summand is at most
$$
2e^{2A\theta^2}\frac{e^{-c_0H_\beta}}{1-e^{-c_1H_\beta}}.
\tag{168.4}
$$
This tends to zero uniformly. Thus the Pell sum equals the displayed
two-term profile times $1+O(\beta^{-1/2})+O(e^{-c_0H_\beta})$.
At integer $x_\beta$ the pair means $m_\beta,m_\beta+1$; the omitted
$m_\beta-1$ is still exponentially negligible relative to $m_\beta$.
At the half-integer switch both retained terms matter; the alternating
correction in (168.3) changes them only by a uniform relative $o(1)$.
Finally, the relative error in Lemma 167.2 is uniform over all large real
$\beta$, by its fixed-$M$ estimate, as is the resolvent normalization
above. Combining these relative estimates proves (168.2). $\square$

## 169. The full lower bound, the selected obstruction, and source credit

**Corollary 169.1 (Full-pressure lower bound and exact selected exponents).** The actual full nine-letter pressure satisfies
$$
P(\beta)-\log\Lambda\ge(D_*-o(1))e^{-C_u\sqrt\beta},\qquad
C_*\approx0.508867,\quad C_u\approx0.559084,\quad D_*\approx0.274009.
\tag{169.1}
$$
For the selected system the constants are exact:
$$
\liminf_{\beta\to\infty}\frac{-\log(P_\uparrow(\beta)-\log\Lambda)}{\sqrt\beta}=C_*,
\quad
\limsup_{\beta\to\infty}\frac{-\log(P_\uparrow(\beta)-\log\Lambda)}{\sqrt\beta}=C_u.
\tag{169.2}
$$
**Proof.** A nearest integer in (168.2) has distance at most $1/2$, which gives (169.1) by (166.2). The logarithm of the two-term sum differs from its largest term's
logarithm by at most $\log2$. The subsequences
$\beta_m=(3a/(2\sqrt2))\tau^{2m}$ and
$\beta'_m=(3a/(2\sqrt2))\tau^{2m+1}$ have $x_\beta=m,m+1/2$,
respectively, attaining both extrema. This proves (169.2). $\square$
The exact pressure of the entire tight/upper-crossing selection is thus
$\log\Lambda+e^{-\Theta(\sqrt\beta)}$. Optimizing only this selection
cannot yield a polynomial excess or a lower bound $ce^{-C\beta^\gamma}$
with $\gamma<1/2$. This is a limitation of this complete selected language.
For the full language the inherited upper bound, with $K$ from §156, is
$$
P(\beta)-\log\Lambda\le
\inf_{N\ge1}\frac1N\log\!\left[K+(9/\Lambda)^N e^{-\beta/(270N)}\right]
=O(\beta^{-1/2}),
\tag{169.3}
$$
using §161.4. Neither (169.2) nor a matching stretched-exponential upper
bound is proved for $P$. Omitted lower crossings can change the other
coordinate and activate third-state dynamics (§164); no arbitrary-word
additivity of optimized loss is assumed. The full modulus gap remains.

**Original problem and attribution.** Tom Meyerovitch and Aidan Young,
*Rationality and computability of the covering radius for sofic shifts*,
[arXiv:2603.21449v1](https://arxiv.org/abs/2603.21449v1), §4,
[equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6), defines the
offline limiting value. Its open [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)
asks for a finite-time algorithm outputting an exact value for arbitrary
primitive graph pairs with payoffs in $\mathbb Q(\sqrt2)$, and whether that
value belongs to the same field. The pinned abstract records only v1,
submitted 22 March 2026; this appendix makes no general resolution claim.
All payoff entries here remain in $\mathbb Q(\sqrt2)$; the real spectral
constants, logarithms and exponentials do not alter that payoff field.

The literal model, guard/assignment reductions, pressure existence,
intercept, norm-six Perron function and earlier bounds are inherited from
§§152–164. Credit for the all-upper-crossing renewal, all-parity Pell sum
and normalized profile belongs to the SSHX flight supplying `q61/proof.txt`
(SHA-256 `eab53a976749495ebf4b9c048ae3f3769ac61c2764362179bc06fe5ed269567d`).
The present independent verification supplies the explicit four-index check
and the uniform relative tail estimate (168.4). Classical best approximation
is proved directly in Lemma 167.1; no unproved Pell classification is used.

The pinned source inventory is `q61/sources.json`
(SHA-256 `a3c561d24ee3de65b1338582344fdfbbc45fd25f4f89bbcc42c8ff1e4d90b0f4`).
All eight repository-file hashes were independently verified at the stated
Theory pin, main `ed8db186920094d80f326bff59b0096234650e7d` and its manifest's
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Main's
`Q61AssignmentGuards.endpointScores_spec`, `matrixMinimum_eq_inf`, and
`assignment_certificate` supply the complete-Bob physical interpretation.
The pinned original HTML has SHA-256
`584c699f38874f3bb2ee38ae7ee13a51c831685f994fbf3894b3280362f28543`.

The flight's exact replay `q61/replay.py` (SHA-256
`522842beecb7e5e7a78cb248607a45fd1152fc1c6ad8fe932a62c418f23bc29c`)
was independently rerun in rational pairs $u+v\sqrt2$, reproducing
`q61/replay-result.json` (SHA-256
`e1e44817ea1713de32071ab6194f6b67016f7097a19544352291cc52d92b99e1`).
It checks 2,916 full-predecessor guards, 612 clipping cases, 1,710 selected
prefixes including 298 mixed-axis lossy prefixes, both increments and both
Pell parities through index 12, exact retained-scalar closed repetitions,
and 13,859 best-approximation denominators. The four-index table was also
checked exactly for $2\le n\le16$. These are finite replay checks;
the infinite-series and uniform asymptotic claims follow from the proofs
above. Numerical renewal diagnostics are auxiliary. No build or new
Lean/kernel verification is claimed.

## 追加锚（本行以下为增补区）

## 170. Actual minimizing-parent shadowing in the full physical band

Continue §§152–169 of *Meyerovitch–Young assignment threshold and coupled rotation, continued II*, at Theory
`87f4ef7fb7dc0c993ba217ffdec70c8dc479c1db`. The interpretation is pinned to main
`b998d096698276e072f2952749bac47d03849c46` and its Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
Retain all nine literal letters, all three Bob predecessors, both literal endpoints, and the actual recurrence
$A(0)=0$, $A(k+1)_j=\min_i(A(k)_i+M_{e_k}(i,j))$, $W(w)=\min_jA(|w|)_j$.
Put $\theta=\sqrt2-1$, $\tau=1+\sqrt2$, $r=3^{-1/2}$, $a=(\log3)/2$,
$\lambda=4/\sqrt3$, $\Lambda=1+2\lambda$. No initial profile is optimized in this pressure.

Write $M_e=m_e+\mathbf1d_e^T$, with the zero-diagonal base matrices of §165 and $\sum_jd_{e,j}=0$.
For an arbitrary initial row define the actual column corrections and total mean loss by

$$
c_{j,k}=A(k)_j-\min_i(A(k)_i+m_{e_k}(i,j))\ge0,\qquad
A(k+1)_j=A(k)_j+d_{e_k,j}-c_{j,k},\qquad D(w;A(0))=\frac13\sum_{k,j}c_{j,k}.
\tag{170.1}
$$

A defect means a step with $\sum_jc_{j,k}>0$; exact ties have zero loss.

**Lemma 170.1 (Full-word four-loss gap).** For every $M\ge1$, every initial row, and every word of length at most $M$,
if there are at least four defects then $D(w;A(0))\ge1/[108(M+1)]$.

Proof. Choose an actual minimizing parent $p(k,j)$ for every column at every time, retaining arbitrary tie choices.
Put $D_j(k)=\sum_{l<k}d_{e_l,j}$ and $C_j(k)=\sum_{l<k}c_{j,l}$. Seek a reference initial row $X$ satisfying

$$
X_j-X_i\le m_{e_k}(i,j)+D_i(k)-D_j(k)\quad\text{for every }k,i,j,
\tag{170.2}
$$

with equality when $i=p(k,j)$, imposed by also including the reversed inequality.
Each right side is $u+v\theta$ with integers $|u|,|v|\le M+1$: a difference of two shift columns is
$0$ or $\pm\delta$, and every base entry is among $0,1,-\theta,-(1-\theta),\theta,1-\theta$.
At $X=A(0)$ the signed deviation from the right side in (170.2) is

$$
A(k)_j-A(k)_i-m_{e_k}(i,j)+C_j(k)-C_i(k)
\le c_{j,k}+C_j(k)-C_i(k)\le3D(w;A(0)).
$$

For a chosen parent the first inequality is equality, and the absolute deviation is at most $3D$,
so the reversed constraints have this same violation bound.
A finite difference-constraint system on three variables is feasible unless it has a negative simple directed cycle:
with no negative cycle, shortest distances from an added zero source give a solution.
Such a simple cycle has at most three edges and weight $u+v\theta$, $|u|,|v|\le3(M+1)$.
If nonzero, its integer norm in $\mathbb Z[\sqrt2]$ is nonzero; its conjugate has modulus less than $12(M+1)$.
Thus a negative cycle has magnitude at least $1/[12(M+1)]$, whereas evaluating its inequalities at $A(0)$ bounds
that magnitude by $9D$. If $D<1/[108(M+1)]$, (170.2) is therefore feasible.

Take an exact solution $X$. The row $X+D(k)$ is a genuine tight reference trajectory: its diagonal candidates
are minimal, and the chosen actual parents tie with them. For a nonempty word its initial phase is in the square by (152.2);
it is only a shadow, not a replacement of the physical start. With $e_j(k)=A(k)_j-X_j-D_j(k)$, the actual minimizing
parent equality and (170.1) give

$$
e_j(k+1)=e_{p(k,j)}(k),\qquad e_j(k+1)=e_j(k)-c_{j,k}\le e_j(k).
\tag{170.3}
$$

All errors remain among the three initial error values. Rank those distinct values increasingly starting at zero,
with ties sharing a rank. The initial sum of ranks is at most $0+1+2=3$; it never increases, and each defect lowers it.
Hence there are at most three defects. The contrapositive proves the stated gap, including off-square states and ties. $\square$

**Proposition 170.2 (Optimal defect count and finite-word gap order).** Three strict losses can occur in a four-letter continuation with arbitrarily small total loss from an actual reachable state. From the prescribed zero row there are full words of increasing length $M$ with four strict losses, two genuine exits from the square, and total mean loss $O(M^{-1})$.

**Proof.** Use signed Pell indices $q_n$ from §167, and put $\epsilon_1=\theta^{n+1}$, $\epsilon_2=\theta^n$. The tight graph reaches $(\theta-\epsilon_1,\theta-\epsilon_2)$ by using the two indices $1-q_{n+1}$ and $1-q_n$. The four letters $X_{-\theta},Y_{-\theta},X_{1-\theta},X_\theta$ then have phases
$$
(0,\theta-\epsilon_2+\epsilon_1),\qquad
(\epsilon_2-\epsilon_1,0),\qquad
(1-\theta+\epsilon_2-\epsilon_1,0),\qquad (1,0).
$$
Their losses are $\epsilon_1/3,(\epsilon_2-\epsilon_1)/3,0$, and $(\epsilon_2-\epsilon_1)/3$, so the total tends to zero.

For the second assertion first reach $(0,1)$ by two positive tight $Y$ moves. With $\epsilon=\theta^n$ and $y=1$, move in $X$ along a shortest tight path to the index $1-q_n$. Its phase is $\theta-\epsilon$. The next $X_{-\theta}$ gives $(0,1+\epsilon)$ with loss $\epsilon/3$. The literal letter $I$ gives $(0,1)$ with another loss $\epsilon/3$. These two updates follow by taking the minima in all three columns of the original matrices. Repeat the excursion twice. Its full word length is $M_n=2+2(|1-q_n|+2)$ and its exact mean loss is $4\epsilon/3$. Since $b_n\theta^n\to1/(2\sqrt2)$, the product of the length and loss tends to $4/(3\sqrt2)$. $\square$

## 171. The tight gap and a full-band inverse on bounded functions

Use the countable invariant state space
$\Omega=\{(x,y)\in(\mathbb Z+\mathbb Z\theta)^2:\max(0,x,y)-\min(0,x,y)\le4\}$.
Indeed, the row-spread comparison of §154 applies to the literal matrices (each row has spread less than $4$),
shift differences lie in $\mathbb Z+\mathbb Z\theta$, and taking a minimum preserves the phase lattice.
Every zero-loss step starts and ends in $[0,1]^2$ by (152.2).
That square's phase lattice is exactly $D^2$, where $D$ has ordinary vertices $k\ne0$ of phase $\{k\theta\}$
and distinct roots $o,b$ of phases $0,1$. Let $C$ be its symmetric adjacency, both roots joined to $-1,1$.
Define $f(o)=f(b)=1$, $f(k)=2r^{|k|}$, and $F=f\otimes f/6$, extended by zero on $\Omega\setminus D^2$.
Then $\sum f^2=6$, $\sum F^2=1$, and $F\in\ell^1\cap\ell^\infty$.
The tight row operator is $B=I+C\otimes I+I\otimes C$ on $D^2$, zero elsewhere.
Set $\langle F,g\rangle=\sum_{v\in\Omega}F(v)g(v)$ and $\Pi g=F\langle F,g\rangle$.

**Lemma 171.1 (Bounded-function gap and four-defect inverse).** There are $R'<R_1<\Lambda$ such that
$\|B^n-\Lambda^n\Pi\|_\infty\le K(R')^n$. If $E_\beta$ consists of all positive-loss literal transitions,
weighted by $e^{-\beta\sum_jc_j/3}$, then, uniformly for complex $|z|\ge R_1$,

$$
R_Q(z)=\sum_{n\ge0}z^{-n-1}(B^n-\Lambda^n\Pi),\quad
H_\beta(z)=R_Q(z)E_\beta,\quad
\|H_\beta(z)^4\|_\infty=o(1),\quad U_\beta(z)=(I-H_\beta(z))^{-1}=O(1).
\tag{171.1}
$$

Proof. On $\ell^2(D)$, $C$ is a finite-rank perturbation of line adjacency plus an isolated vertex,
so its essential spectrum is $[-2,2]$. For a real eigenvalue $t$ outside that interval, the half-line solutions
are decaying geometric sequences with ratio $\zeta$, $|\zeta|<1$, $t=\zeta+\zeta^{-1}$.
The two root equations force equal root values, and the equations at $\pm1$ force each half-line amplitude
to equal their sum. A nonzero eigenvector therefore requires $t=4\zeta$, giving exactly the simple eigenvalues
$\pm\lambda$; their eigenvectors are $f$ and its bipartite sign change. There are no other spectral points outside
$[-2,2]$. Tensor splitting now gives $\|B^n-\Lambda^n\Pi\|_2\le R^n$, $R=3+\lambda<\Lambda$.
The zero block on the rest of $\Omega$ satisfies the same bound, including $n=0$.

For a square vertex $v$, the support of its $B^n$ row is a graph ball of size $O((n+1)^2)$.
On that ball, Cauchy–Schwarz bounds the absolute row sum of $B^n-\Lambda^n\Pi$ by $K(n+1)R^n$.
Write $|v|$ for the sum of its absolute ordinary indices, roots having index zero.
Outside the ball the row is $-\Lambda^nF(v)F(w)$. Since
$\operatorname{dist}(v,w)\le |v|+|w|+4$, $F(v)\le Kr^{|v|}$, and the index shell of radius $k$ has $O(k+1)$ vertices,
its absolute tail sum is at most $K(n+1)^3(\Lambda r)^n$, uniformly in $v$.
For $|v|\ge n-4$ this follows from summability; otherwise sum over $|w|>n-4-|v|$.
Off-square rows vanish for $n\ge1$, and $n=0$ is bounded directly.
Choose $\max(R,\Lambda r)<R'<R_1<\Lambda$. Absorbing the polynomials proves the asserted norm gap and convergence of $R_Q$.

Here $\|E_\beta\|_\infty\le9$, but this norm need not tend to zero.
Write $S_\beta=S_\beta(r)$ and $h_b$ exactly as in (166.1)–(168.1).
For a square source, an upper $X$ defect of size $\varepsilon$ has postphase $(1,y)$;
a lower $X_{-u}$ defect, $\varepsilon=u-x>0$, has postphase $(0,y+\varepsilon)$ and loss $\varepsilon/3$,
even if $y+\varepsilon>1$. The formulas follow by taking all three column minima; $Y$ swaps coordinates.
Reflection $x\mapsto1-x$ exchanges lower and upper weights with the same positive increment, and preserves $f$,
including interchange of the two roots. Therefore

$$
\|\langle F,E_\beta\,\cdot\,\rangle\|\le K(2S_\beta+h_b)=O(S_\beta),\qquad
\|\Pi E_\beta\|_\infty=O(S_\beta)=o(1).
\tag{171.2}
$$

No restriction on the target is needed in this estimate. The Pell profile (168.1)–(168.2) gives
$h_b=o(S_\beta)$, $S_{2\beta}=o(S_\beta)$ and $e^{-c\beta}=o(S_\beta)$ for every $c>0$;
for the middle assertion use $\sqrt2 C_\ast>C_u$, with the constants of §168.

Truncate each of the four $R_Q$ series at $n=M$. The norm error in their product is
$O((R'/R_1)^{M+1})$, uniformly in $\beta,z$, since the other factors are uniformly bounded.
Expand each retained $B^n-\Lambda^n\Pi$. Any term containing $\Pi$ has a following $E_\beta$ and tends to zero by (171.2).
Every remaining term is a positive sum over paths with four defects and length at most $4(M+1)$.
Lemma 170.1 bounds its row sum by
$9^{4(M+1)}\exp\{-\beta/[108(4(M+1)+1)]\}$.
For fixed $M$ this tends to zero. Taking $\beta\to\infty$ first, then $M\to\infty$, proves $\|H_\beta^4\|=o(1)$.
Finally
$U_\beta=(I+H_\beta+H_\beta^2+H_\beta^3)(I-H_\beta^4)^{-1}$
is uniformly bounded and analytic throughout $|z|>R_1$ for large $\beta$, and bounded also on its boundary. $\square$

## 172. A simple spectral zero and the prescribed-start pressure

**Theorem 172.1 (Full-band spectral reduction).** For all sufficiently large $\beta$, the full weighted operator
$A_\beta=B+E_\beta$ on $\ell^\infty(\Omega)$ has exactly one spectral point in $|z|\ge R_1$.
It is a simple real eigenvalue $z_\beta>\Lambda$, and the actual zero-start, free-terminal pressure is $P(\beta)=\log z_\beta$.

Proof. For $(z-A_\beta)u=v$, put $c=\langle F,u\rangle$. The complementary and Perron equations are

$$
u=U_\beta(z)(R_Q(z)v+cF),\qquad
[z-\Lambda-\alpha_\beta(z)]c
=\langle F,v\rangle+\langle F,E_\beta U_\beta(z)R_Q(z)v\rangle,
\quad \alpha_\beta(z)=\langle F,E_\beta U_\beta(z)F\rangle.
\tag{172.1}
$$

These identities hold also at $z=\Lambda$: $R_Q$ is the inverse on $\ker\Pi$ and $\Pi R_Q=0$,
so $\Pi U_\beta=\Pi$. By (171.2), $|\alpha_\beta(z)|\le KS_\beta$ uniformly in $|z|\ge R_1$.
A fixed circle of radius less than $\Lambda-R_1$ about $\Lambda$ encloses a disk in $|z|>R_1$. Rouché's theorem gives exactly one zero,
counting multiplicity, of $z-\Lambda-\alpha_\beta(z)$ inside the circle.
Outside the circle its distance term dominates $KS_\beta$, so (172.1) gives the resolvent everywhere else in this region.
The zero is real by conjugation and satisfies $z_\beta-\Lambda=O(S_\beta)$.
It produces a rank-one simple pole: at $v=F$ the scalar numerator is exactly one,
and $\langle F,U_\beta(z)F\rangle=1$. Thus the pole cannot cancel.

The upper-only language of §166 is contained in the full language and has row growth
$e^{P_\uparrow(\beta)}>\Lambda$. Hence the spectral radius of $A_\beta$ exceeds $\Lambda$;
the unique outside spectral point is consequently $z_\beta>\Lambda$.
Its Riesz projection $\Pi_\beta$ satisfies, for any fixed $R_2\in(R_1,\Lambda)$ and each fixed large $\beta$,

$$
A_\beta^n=z_\beta^n\Pi_\beta+O_\beta(R_2^n)\quad\text{in bounded operator norm}.
\tag{172.2}
$$

This follows from the spectral radius formula on the complementary invariant subspace.
In particular $\Pi_\beta=\lim_nz_\beta^{-n}A_\beta^n$ is positive.
Its coefficient $(\Pi_\beta\mathbf1)(o,o)$ must be strictly positive: otherwise the full row sum at $(o,o)$
would be $O_\beta(R_2^n)$, contradicting comparison with the upper-only row sum of exponential rate greater than $\Lambda$.
This argument requires no irreducibility involving off-square states.

Every labelled word has a unique physical path from $(o,o)$, and all labels, including coincident targets, are counted.
The weighted row sum $(A_\beta^n\mathbf1)(o,o)$ is therefore $\sum_{|w|=n}e^{-\beta D(w;0)}$.
The band bound gives $-D(w;0)-4\le W(w)\le-D(w;0)$, so

$$
e^{-4\beta}(A_\beta^n\mathbf1)(o,o)\le\sum_{|w|=n}e^{\beta W(w)}
\le(A_\beta^n\mathbf1)(o,o).
\tag{172.3}
$$

Taking $n\to\infty$ at fixed $\beta$, (172.2) proves $P(\beta)=\log z_\beta$ with exactly the prescribed endpoints. $\square$

## 173. The first two connected defects, including an off-square second step

**Lemma 173.1 (Double charge and connected suppression).** Uniformly for $z$ in a fixed neighborhood of $\Lambda$
contained in $|z|>R_1$, and for $k=1,2,3$,
$\langle F,E_\beta(R_Q(z)E_\beta)^kF\rangle=o(S_\beta)$.

Proof. Truncating each $R_Q$ series at $n=M$ costs $O(S_\beta q^{M+1})$, $q=R'/R_1<1$,
because the initial functional $\langle F,E_\beta\,\cdot\,\rangle$ has norm $O(S_\beta)$.
In the finite expansion, every term with an internal $\Pi$ is $O_M(S_\beta^2)$ by (171.2).
It remains to bound the nonnegative sums
$\langle F,E_\beta B^{n_1}E_\beta\cdots B^{n_k}E_\beta F\rangle$, $0\le n_l\le M$.
After the second defect all remaining factors have bounded norm depending only on $M$.
Thus it suffices to bound the first two defects against a bounded final test function.

Suppose the first defect acts in $X$, and the other source index is $j$, either root being allowed at index zero.
The part $|j|>J$ is at most $K_MS_\beta T_J$, where
$T_J=\sum_{|j|>J}f(j)\to0$, by the reflection estimate used in (171.2) and the fixed subsequent word count.
For $|j|\le J$, a first upper defect has exact postphase $(1,\phi(j))$, independent of its acted source index.
A first lower defect of size $\varepsilon$ has postphase $(0,\phi(j)+\varepsilon)$;
use reference $(0,\phi(j))$. In row representatives the latter error is $(0,0,\varepsilon)$, up to a common constant.
At each intervening actual tight step the three nonnegative corrections in (170.1) sum to zero. Each correction vanishes, so the actual row follows its diagonal shift even if other predecessors tie. Define the formal reference by adding the same diagonal shifts. The difference holds componentwise throughout the gap, and the formal translate may leave the square.

For the attempted second letter, each reference advantage has the form
$g_{pj}=R_j-R_p-m_e(p,j)$; the actual correction in column $j$ is the maximum of its actual advantages,
including the diagonal zero. As the bounded transverse source, intervening tight word, and second letter vary,
all reference advantages form a finite set. Choose $\delta_{J,M}>0$ no larger than the absolute value of every nonzero
member (choose one if all vanish). After a first upper, any second defect costs at least $\delta_{J,M}/3$.
After a first lower, either $\varepsilon\ge\delta_{J,M}/3$, so the first already costs at least $\delta_{J,M}/9$,
or every actual advantage differs from its reference by $0$ or $\pm\varepsilon$ with $\varepsilon<\delta_{J,M}/3$.
In the latter case a positive reference advantage gives a second loss at least $2\delta_{J,M}/9$;
a negative one stays negative; a zero one can become positive only by exactly $\varepsilon$.
If no positive reference advantage occurs at a lossy column, the second total mean loss is therefore at least
$\varepsilon/3$, and the two weights together are at most $e^{-2\beta\varepsilon/3}$.
This includes $n=0$ when the first lower already leaves the square. For $n>0$, an off-square first target has no tight continuation.
The $Y$ case is the coordinate swap.

The cases with a fixed positive loss contribute $O_{J,M}(e^{-c_{J,M}\beta})$ by summability of $F$ and the finite word count.
In the double-charge case, summing the first lower source weight by reflection bounds the contribution by
$K_{J,M}(S_{2\beta}+h_{2\beta}(b))=o(S_\beta)$.
Consequently each connected scalar, divided by $S_\beta$, has upper absolute limit at most
$Kq^{M+1}+K_MT_J$ as $\beta\to\infty$.
Take $\beta\to\infty$ first with $J,M$ fixed, then $J\to\infty$ with $M$ fixed, and finally $M\to\infty$.
This proves the lemma without interchanging a growing cutoff with the low-temperature limit. $\square$

Since $\|H_\beta^4\|=o(1)$ and $U_\beta=O(1)$, the inverse in (171.1) also gives
$U_\beta=I+H_\beta+H_\beta^2+H_\beta^3+o(1)$ in operator norm.
Multiplying its remainder on the left by $\langle F,E_\beta\,\cdot\,\rangle$ makes it $o(S_\beta)$.
Thus at the actual spectral zero,

$$
z_\beta-\Lambda=\langle F,E_\beta F\rangle+o(S_\beta).
\tag{173.1}
$$

## 174. Literal upper pairing and the exact full consecutive-Pell profile

**Lemma 174.1 (The surviving Perron pairing).** Splitting square-source defects into upper and lower clips,
$\langle F,E_{\rm up,\beta}F\rangle=(2S_\beta+h_b)/3$ and
$\langle F,E_{\rm low,\beta}F\rangle=o(S_\beta)$.

Proof. For one upper $X$ clip the target has acted Perron value $f(b)=1$ and unchanged transverse value.
Since $F=f\otimes f/6$ and $\sum f^2=6$, its entire pairing is
$(2S_\beta+h_b)/6$. The second coordinate gives the same contribution, proving the exact upper formula.
For a lower $X$ clip with source index $i$ and decrement $u=\theta$ or $1-\theta$, put respectively
$q=1-i$ or $q=-1-i$. Then $\varepsilon=u-\phi(i)=\{q\theta\}>0$ and $|i|\ge|q|-1$;
the root $o$ is included with $i=0$, whereas $b$ cannot be a lower source.
At square targets the transverse index changes from $j$ to $j+q$, with literal output $b$ when their sum has index zero.
The duplicate endpoints change only a uniform constant in the bound

$$
\sum_{j\in\mathbb Z}r^{|j|+|j+q|}
=r^{|q|}\left(|q|+1+\frac{2r^2}{1-r^2}\right).
$$

Off-square targets have $F=0$. Hence the lower pairing, in both axes, is bounded by
$K\sum_{q\ne0}(|q|+1)r^{2|q|}e^{-\beta\{q\theta\}/3}$.
Write $\tau^n=a_n+b_n\sqrt2$ as in §167. For $b_n\le|q|<b_{n+1}$, Lemma 167.1 gives
$\{q\theta\}\ge\theta^n$. Summing the geometric tails bounds this last expression by
$K\sum_{n\ge1}(b_n+1)e^{-2ab_n-\beta\theta^n/3}$.
The exact formula for $b_n$ rewrites its exponent as
$\sqrt2 C_\ast\sqrt\beta\cosh(L(n-\widetilde x_\beta))+O(1)$,
where $L=\log\tau$ and $\widetilde x_\beta=\log_\tau\sqrt{\sqrt2\beta/(3a)}$.
Also $b_n+1\le K\sqrt\beta\,\tau^{|n-\widetilde x_\beta|}$ for large $\beta$.
Grouping by integer distance from $\widetilde x_\beta$ and using the exponential growth of the hyperbolic cosine
therefore bounds the sum by $O(\sqrt\beta\,e^{-\sqrt2 C_\ast\sqrt\beta})$.
This is $o(S_\beta)$ by (168.1)–(168.2) and $\sqrt2 C_\ast>C_u$. $\square$

**Theorem 174.2 (Exact full nine-letter low-temperature profile).** For the full physical example of Theorem 152.1,
with the all-zero initial Bob row and free terminal minimum, as $\beta\to\infty$,

$$
\boxed{\ P(\beta)-\log\Lambda
=(1+o(1))(P_\uparrow(\beta)-\log\Lambda)
=(1+o(1))\frac{2\lambda}{3\Lambda}\sum_{n\ge2}e^{-ab_n-\beta\theta^n/3}.\ }
\tag{174.1}
$$

More explicitly, with the unchanged constants and phase of §168,

$$
\begin{gathered}
L=\log\tau,\quad C_\ast=\sqrt{\frac{\log3}{3\sqrt2}},\quad C_u=C_\ast\cosh(L/2),\quad
D_\ast=\frac{2\lambda}{3\Lambda},\quad H_\beta=C_\ast\sqrt\beta,\\
x_\beta=\log_\tau\sqrt{\frac{2\sqrt2\beta}{3a}},\quad
m_\beta=\lfloor x_\beta\rfloor,\quad s_\beta=x_\beta-m_\beta,\\
\boxed{\ P(\beta)-\log\Lambda=(D_\ast+o(1))
\left[e^{-H_\beta\cosh(Ls_\beta)}+e^{-H_\beta\cosh(L(1-s_\beta))}\right].\ }
\end{gathered}
\tag{174.2}
$$

The relative error is uniform in $s_\beta\in[0,1)$, including its half-integer switch.
Thus the full excess is $e^{-\Theta(\sqrt\beta)}$, and its exact logarithmic envelopes are

$$
\liminf_{\beta\to\infty}\frac{-\log(P(\beta)-\log\Lambda)}{\sqrt\beta}=C_\ast,\qquad
\limsup_{\beta\to\infty}\frac{-\log(P(\beta)-\log\Lambda)}{\sqrt\beta}=C_u.
\tag{174.3}
$$

Proof. Equations (173.1) and Lemma 174.1 give $z_\beta-\Lambda=(2/3+o(1))S_\beta$.
By Theorem 172.1, $P-\log\Lambda=(2/(3\Lambda)+o(1))S_\beta$.
Substitution of (167.4), (168.1), and the uniform two-term estimate (168.2) proves (174.1)–(174.2).
The logarithm of a two-term positive sum differs from the logarithm of its larger term by at most $\log2$.
The phases $x_\beta=m$ and $m+1/2$, obtained respectively at
$\beta_m=(3a/(2\sqrt2))\tau^{2m}$ and $\beta'_m=(3a/(2\sqrt2))\tau^{2m+1}$,
attain the lower and upper envelope constants. This proves (174.3). $\square$

**Corollary 174.3 (Exponential relative suppression of the extra paths).** There are constants $c,C>0$ such that for all sufficiently large $\beta$,
$$
0\le P(\beta)-P_\uparrow(\beta)
\le C e^{-c\sqrt\beta}\bigl(P_\uparrow(\beta)-\log\Lambda\bigr).
$$

**Proof.** Evaluate the scalar estimates at each of the two dominant real spectral parameters, which are at least $\Lambda$. A normalized tight factor $B^n/z^{n+1}$ has uniformly bounded norm by the complementary estimate. The normalized projection term $\Lambda^n\Pi/z^{n+1}$ also has bounded norm. Choose $M=J=\lfloor\alpha\sqrt\beta\rfloor$ with a sufficiently small fixed $\alpha>0$. The complementary resolvent tail at $M$ then decays as $O((R'/\Lambda)^M)$. In the fourfold norm estimate the retained time sums have at most $(M+1)^4$ terms. A term containing a projection costs $O(S_\beta)$, while any other term has total four-defect loss at least $1/[108(4(M+1)+1)]$. Its weighted norm is bounded by the corresponding exponential penalty times the normalized tight row counts and the bounded clip multiplicities. These estimates give $\|H^4\|=O(e^{-c_0\sqrt\beta})$ for some $c_0>0$.

In the scalar connected terms of orders one through three, the normalized tight factors likewise give at most a polynomial prefactor in $M$. The transverse tail is bounded by $O(S_\beta r^J)$ per choice of the times, and terms containing a projection are $O(S_\beta^2)$. For bounded transverse indices, each reference candidate advantage has the form $u+v\theta$ with $|u|,|v|\le J+M+4$. This uses the phase formula $\{j\theta\}=j\theta-\lfloor j\theta\rfloor$, the literal endpoints and the one-letter increments. Its nonzero magnitude is therefore at least $1/[4(J+M+4)]$. The fixed-margin case of the first-two-defect bound costs at least $1/[36(J+M+4)]$ in mean loss. Choose $\alpha$ so that $1/(72\alpha)>C_u$. The other case contributes $O(S_{2\beta}+h_b(2\beta))$ per time choice. By (168.2) and $\sqrt2\,C_*>C_u$, both terms are $O(S_\beta e^{-c_1\sqrt\beta})$ after the polynomial time count, for some $c_1>0$. The single lower pairing has the same faster order, and the inverse remainder costs $O(S_\beta\|H^4\|)$.

The calculation also applies to the positive-only operator by restriction of the paths. Both dominant scalar displacements are therefore $(2S_\beta+h_b)/3+O(S_\beta e^{-c\sqrt\beta})$. The logarithm has bounded derivative near $\Lambda$, and (168.1) identifies $S_\beta$ up to a bounded factor with the positive-only pressure excess. Inclusion of the physical words gives the nonnegative lower bound. $\square$

This closes the full-language modulus gap recorded in §169 for this specified primitive nine-letter example:
repeated lower clips and genuine off-square excursions affect only the relative $o(1)$ term.
Its original offline horizon maximum and limiting value remain exactly zero, as proved in §152.
The external problem is Meyerovitch–Young, *Rationality and computability of the covering radius for sofic shifts*,
[arXiv:2603.21449v1](https://arxiv.org/abs/2603.21449v1), §4 [equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)
and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1).
The result here concerns one fixed payoff assignment in $\mathbb Q(\sqrt2)$; it supplies neither an exact-value algorithm
nor a field-membership theorem for arbitrary primitive graph pairs. The real pressure constants do not change the payoff field.

The literal model and selected Pell profile, including their source credit, are inherited from §§152–169.
The full-band argument above unifies and independently audits the owner drafts `square-pressure-proof.txt` and
`full-pressure-extension.txt`; no separate square-pressure theorem is needed.
At the stated main pin, `Q61AssignmentGuards.endpointScores_spec`, `matrixMinimum_eq_inf`, and `assignment_certificate`
anchor respectively the offline endpoint recurrence, free terminal minimum, and assignment interpretation.
The new full-pressure theorem is proved here mathematically; no new Lean build or kernel verification is asserted.

Exact arithmetic in $\mathbb Q(\sqrt2)$ checked all 6,561 four-letter words, including 1,376 with outside-square visits. Further checks covered 150 near-tie words, the actual minimizing-parent equalities for small-loss words, both sharpness constructions in Proposition 170.2, and four explicit two-loss reentries from the prescribed zero row. The replay script has SHA-256 `a19ff6f2247aa6961d349696cc47d94160861fb12058fddb08a9e06fbd235868`. These checks cover finite instances of the literal row updates. The pressure proof uses the estimates above.

## 追加锚（本行以下为增补区）

## 175. Minimizing-parent shadowing with changing assignments

Let $F$ be a number field of degree $s$ in a fixed real embedding.
Let $\mathcal A$ be a finite alphabet of $n\times n$ min-plus matrices
with entries in $F\cup\{+\infty\}$. Assume each matrix $A$ has a finite
perfect assignment. Choose a minimum-cost assignment $\pi_A$ from
output columns to input rows and write $a_A(j)=A(\pi_A(j),j)$.
Take an integer $q\ge1$ clearing the denominators of the finite
entries into the ring of integers of $F$. Let $B\ge1$ bound the
absolute values of all conjugates of those scaled entries.

**Theorem 175.1 (Coupled assignment shadowing).** For a word of
length $m\ge1$, let $x^t_j=\min_i(x^{t-1}_i+A_t(i,j))$ and set
$$
d_t(j)=x^{t-1}_{\pi_{A_t}(j)}+a_{A_t}(j)-x^t_j,\qquad
L=\frac1n\sum_{t,j}d_t(j).
$$
Choose any actual minimizing predecessor in every column at every
step, with all ties allowed. If
$$
L<\frac{1}{q n[n(2m+1)B]^{s-1}},
\tag{175.1}
$$
there is a second trajectory for the same word on which all chosen
actual predecessors and all assigned predecessors minimize. One
can take its initial row in $F^n$. Also one can take an initial
row at distance at most $nL$ in sup norm from $x^0$, with the
same field guarantee when $x^0\in F^n$.
The actual word has at most $n(n-1)/2$ strictly positive $d_t(j)$,
counted across time and columns. Along the assigned permutations,
the deviations from the second trajectory are nonincreasing and
take values in the original set of deviations.

**Proof.** Transport an initial label and an offset to each
column by the successive assigned permutations. Thus $k_0(j)=j$,
$b_0(j)=0$, and
$$
k_t(j)=k_{t-1}(\pi_{A_t}(j)),\qquad
b_t(j)=b_{t-1}(\pi_{A_t}(j))+a_{A_t}(j).
$$
The formal assigned row starting from $y$ at time $t$ is
$z^t_j=y_{k_t(j)}+b_t(j)$. At $y=x^0$, denote the correction $z^t_j-x^t_j$ by
$C_{k_t(j)}(t)$. Each $C_i$ starts at zero and is nondecreasing,
with $\sum_i C_i(m)=nL$.

Ask that $z^t_j\le z^{t-1}_i+A_t(i,j)$ for all finite candidates,
and impose equality for the selected actual minimizing parent in
each column. These are difference inequalities in the $n$ initial
labels. Their weights consist of at most $2m+1$ signed literal
entries. At $y=x^0$, each inequality with initial-label tail $u$
and head $v$ has violation at most $C_v(t_v)-C_u(t_u)$, at
the respective times of its two candidates. The same bound holds
for the reversed half of a selected equality because that
predecessor minimizes on the actual trajectory. Every vertex in a
simple directed constraint cycle occurs once as a head and once
as a tail. Its net correction is bounded by $C_i(m)$, even when
the two times differ. Hence the magnitude of a negative simple
cycle is at most $nL$.

A negative simple cycle has length at most $n$. Its scaled weight
is a nonzero algebraic integer whose other conjugates have absolute
value at most $n(2m+1)B$. Its absolute value in the chosen embedding
is therefore at least $[n(2m+1)B]^{-(s-1)}$ by the integer norm.
The upper bound $qnL$ contradicts (175.1). Shortest-path potentials
give a feasible row in $F^n$. To obtain a nearby row, subtract the
differences of $x^0$ from the inequality weights and add a zero source.
The same head and tail calculation applies along each simple path.
The starting vertex contributes at most zero and the ending vertex
at most its $C_i(m)$. Each shortest-path correction lies in $[-nL,0]$.

On a feasible second trajectory $z$, put $h^t_j=x^t_j-z^t_j$.
The selected actual minimizing parent copies its previous
deviation into $h^t_j$. The assigned parent gives
$h^t_j=h^{t-1}_{\pi_{A_t}(j)}-d_t(j)$. Thus in the transported
labels every deviation retains one of its initial values and
never increases. Rank the distinct initial values in increasing
order from zero. The sum of the initial ranks is at most
$n(n-1)/2$, even with repeats. Every positive $d_t(j)$ reduces
the sum by at least one. This proves the bound. $\square$

## 176. Primitive graph blocking and the tight-word test

**Corollary 176.1 (Physical primitive pairs).** In the offline game
of Meyerovitch–Young, let the payoffs belong to $F$ and let Bob's
graph be primitive. Choose an integer $k\ge1$ with positive
$k$-th adjacency power for Bob. Form the finite alphabet of matrix
products of legal Alice $k$-edge walks, keeping each block's
source, target and constituent labels. Theorem 175.1 applies to
the blocked trajectories from the prescribed physical zero row
for every Alice start. For $F=\mathbb Q(\sqrt2)$ the admissible
loss scale is inverse linear in the number of blocks.

**Proof.** In one step put $+\infty$ on missing Bob transitions
and take the least payoff among parallel legal Bob edges with the
same endpoints. Minimizing the total cost over full Bob responses
gives exactly the min-plus recurrence. Each $k$-step matrix is
finite because each pair of Bob vertices has a legal $k$-edge walk.
A blocked update therefore has a finite perfect assignment. The
final free Bob endpoint is still the minimum of the final row.
For a remainder of fewer than $k$ edges, use the original
recurrence on that row. The statement counts losses of block
assignments, with individual assignments available whenever the
literal letters already have finite matchings. $\square$

**Proposition 176.2 (Finite-word criterion).** In Theorem 175.1
write $A_w$ for the min-plus product and $c_w$ for the sum of the
chosen assignment costs of its letters. The word admits a
zero-loss trajectory from some row if and only if the minimum
assignment cost of $A_w$ equals $c_w$.

**Proof.** The composed assigned paths provide an assignment of
cost at most $c_w$ in the product. Every product assignment
bounds the sum of output scores minus input scores from above.
Thus zero loss implies equality. Conversely, at equality the
composed assignment realizes the product minimum and its chosen
paths realize the corresponding entries of $A_w$. The
difference inequalities making that product assignment minimize
each output column have no negative cycle, since such a cycle
would improve the assignment by a cyclic exchange. Choose its
shortest-path potentials as the initial row. The total loss
along this row is zero, and every intermediate column loss
is nonnegative. Each is therefore zero. This criterion allows
arbitrary initial rows. At the fixed zero row the actual
recurrence checks whether the word is tight there. $\square$

## 177. A strict-loss witness with incompatible optimal assignments

**Proposition 177.1 (Physical sharp count).** A complete three-state
Bob game with three Alice loop letters has uniquely optimal
assignments that do not commute. The physical zero start realizes
three strict column losses, and one assigned shadow retains every
selected minimizing parent.

**Proof.** Let $\epsilon=(\sqrt2-1)/10$ and set
$h=(0,-\epsilon,-2\epsilon)$. In source-to-target notation use
the permutations $(1,0,2)$, $(1,2,0)$, $(2,1,0)$ in image-list
order. Their successive compositions are $f_t$, starting at the
identity and ending at the identity at time three. At step $t$ put
$A_t(u,v)=h_v-h_u+w_t(u,v)$. Set $w_t=0$ on the preferred
assignment and on the single extra edge $(f_{t-1}(i),f_t(j))$.
Set $w_t=1$ everywhere else. Choose $(i,j)=(1,2),(0,2),(0,1)$
in that order. The permutation is uniquely optimal, since in
transported labels each extra zero edge lacks a return zero edge.
The matrices give literal complete Bob moves.

In transported labels the physical zero input is $(0,\epsilon,2\epsilon)$
after subtracting $h$. The three extra edges successively replace the
upper value by $\epsilon$, then zero, then replace the middle value by
zero. Each is one strict loss of $\epsilon$. The constant zero row in
these coordinates is an exact shadow, where the three extra edges tie.
In original labels the final row is $h$ and the free-endpoint score
is $-2\epsilon$. The mixed matrix difference on rows and columns
$0,1$ equals $2,2,-1$ respectively in the three matrices. Thus no
single letter-independent matrix plus per-letter row and column
potentials represents all three. $\square$

**Proposition 177.2 (Product tightness can miss selected parents).**
For two Bob states take the three complete letters
$$
A_k=egin{pmatrix}0&1\\-k\epsilon&0end{pmatrix},qquad k=1,2,3 .
$$
Every product has assignment cost zero, since $(-3\epsilon,0)$
is simultaneously tight. Yet the word $A_1A_2A_3$ from zero
has successive first scores $-\epsilon,-2\epsilon,-3\epsilon$
and unchanged second score. The three actual strict parents would
require the same shadow difference to equal three distinct numbers.
This separates the wordwise product criterion from preservation of
selected parents. Both Alice and Bob can be primitive.

## 178. Provenance and scope of the coupled estimate

The offline recurrence and Question 6.1 are from Meyerovitch and
Young, arXiv:2603.21449v1. Section 161 treats product assignments
for the nine-letter graph. Sections 170–174 prove the sharper
defect count for its common-diagonal model. Theorem 175.1 uses
time-dependent transported labels to retain actual minimizing
parents for varying permutations. The assignment ceiling and
closed guard reduction for complete three-state Bob are in
Theorem 2.2 of the original volume. Its Theorem 22.1 gives the
exact-output obstruction for a representation with decidable
zero comparison. Universal field membership in Question 6.1 and
Lean formalization of the present estimate remain outstanding.
[Original question](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) ·
[Exact-output obstruction](https://github.com/the-omega-institute/trureturing-source-theories/pull/68)

## 追加锚（本行以下为增补区）

## 179. The exact large-radius loss of separated critical components

Use the primitive Alice graph with prescribed initial vertex and free terminal vertex, complete two-state Bob, and the common-radius matrices below on every Alice edge. Both Bob endpoints are free. Thus the literal min-plus row starts at $A^0=(0,0)$, its update is $A'_j=\min_i(A_i+Q_e(i,j))$, and the offline word score is $F=\min(A_0,A_1)$. Write $x=A_0-A_1$, $m=(A_0+A_1)/2$, $K=\mathbb Q(\sqrt2)$ in its positive real embedding, and $W=2R$ with $R>0$ in $K$.

$$
Q_e(R)=\begin{pmatrix}t_e+d_e/2&t_e+d_e/2+R\\t_e-d_e/2+R&t_e-d_e/2\end{pmatrix},\qquad
x'=\operatorname{clip}_{[-R,R]}(x+d_e),\qquad
m'-m=t_e-\tfrac12|x+d_e-x'|,\qquad F=m-|x|/2.
\tag{179.1}
$$

Retain the fixed data $d_e,t_e\in K$, the interior minimizer $h\in K$ with $|h|<1/2$, the upper value $\Lambda$, and the graph potential and slacks satisfying $t_e-hd_e=\Lambda+U(w)-U(v)-c_e$ for every edge $e$ from $v$ to $w$. Assume every cyclic strongly connected component of the critical graph $\{e\mid c_e=0\}$ has one strict sign on its directed simple cycle shifts. The literal limiting value $V_R$ takes the horizon to infinity at each fixed radius. This refines the reciprocal-width estimate in the predecessor without changing its game or endpoint convention. [Continuation I §97, Theorems 97.5–97.6](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

**Theorem 179.1 (Exact leading coefficient from a finite cycle ratio).** For each cyclic critical component $i$, let $\sigma_i\in\{+1,-1\}$ be its cycle sign and put $\mu_i=\min_C|\sum_{e\in C}d_e|/|C|>0$, where $C$ ranges over its directed simple cycles. Form a finite two-level graph with vertices $(i,0),(i,1)$ for every critical component, including acyclic singletons. Each original edge $e$ from component $i$ to component $j$ gives a horizontal edge $(i,b)\to(j,b)$ at each level $b$, of cost $c_e$ and benefit zero. Each cyclic component also has a zero-cost traversal edge of benefit $1/\mu_i$, from level zero to level one for $\sigma_i=+1$, and in the reverse direction for $\sigma_i=-1$. For total cost $c(D)$ and benefit $b(D)$ define

$$
\Gamma=\min_{D\text{ directed simple cycle},\ b(D)>0}\frac{c(D)}{b(D)}.
\tag{179.2}
$$

The minimum exists, is positive, and is exactly computable in $K$. With a remainder constant depending only on the fixed finite input and fixed interior dual solution,

$$
V_R=\Lambda-\frac{\Gamma}{2R}+O(R^{-2})\qquad(R\to\infty,\ R\in K).
\tag{179.3}
$$

Every minimizing positive-benefit cycle supplies one legal offline Alice schedule from the prescribed start whose literal score rate has this accuracy.

*Proof.* Interior optimality puts zero in the convex hull of the slopes of the active cycle lines defining $\Lambda$. Every active cycle is critical, and the sign hypothesis excludes zero shift. Thus critical cycles of both signs exist. Strong connectivity of Alice gives horizontal routes between their components in both directions. Their two traversal edges and these routes form a positive-benefit closed walk, whose simple-cycle decomposition contains a positive-benefit cycle. Such a cycle must traverse both upward and downward. If its cost were zero, all its horizontal edges would be critical. A closed walk cannot leave and return to a component in the critical condensation DAG, so all its vertices would belong to one component. Its sole traversal edge has only one direction, making closure with positive benefit impossible. Therefore every candidate has positive cost. Finite enumeration and exact arithmetic and order in $K$ compute $\Gamma>0$.

Put $z=x+d_e-x'$ at each physical step, $C=\sum c_e$, $Z=\sum|z|$, and $\delta=1/2-|h|>0$. The exact signed identity is

$$
m'-m=\Lambda+U(w)-U(v)+h(x'-x)-c_e+hz-|z|/2.
\tag{179.4}
$$

Consequently every length-$n$ word has $F\le n\Lambda-(C+\delta Z)+B_R$, where $B_R$ is uniform over words and horizons at fixed $R$. Indeed, $U$ and $hx$ telescope and $F=m-|x|/2$ has bounded terminal correction. This is precisely the physical loss identity in the predecessor. [Continuation I §97, equation (97.13)](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

All cycle sums of the two-level edge weight $c-\Gamma b$ are nonnegative. Shortest-path distances from an auxiliary source with zero edges to every vertex give a potential $\Phi$ satisfying

$$
c-\Gamma b\ge\Phi(\mathrm{target})-\Phi(\mathrm{source}).
\tag{179.5}
$$

The sign follows directly from the shortest-path inequality $\Phi(\mathrm{target})\le\Phi(\mathrm{source})+c-\Gamma b$. Interpolate $\Phi_i(y)$ affinely between its two endpoint values, with $y=(x+R)/W\in[0,1]$. For an original horizontal edge the endpoint inequalities interpolate to $c_e\ge\Phi_j(y)-\Phi_i(y)$. Replacing $y$ by the physical $y'$ in the target potential incurs an error at most a fixed constant divided by $W$, because $|x'-x|\le|d_e|$.

Split a physical word at each noncritical edge and at every critical edge between distinct components. Each remaining piece uses only internal critical edges. In a cyclic component $i$, let its length be $\ell$, endpoints be $y,y'$, and total clipping be $Z_i$. Deleting simple cycles leaves a simple path of uniformly bounded length and shift. The deleted cycles have sign $\sigma_i$ and total length at most their absolute total shift divided by $\mu_i$. Since the piece's total shift is $W(y'-y)+\sum z$, there is a fixed $K_0$ such that

$$
\ell\le\frac{W\sigma_i(y'-y)}{\mu_i}+K_0(1+Z_i).
\tag{179.6}
$$

For motion in direction $\sigma_i$, the traversal inequality (179.5) and affine interpolation give $\Gamma\sigma_i(y'-y)/\mu_i+\Phi_i(y')-\Phi_i(y)\le0$. For opposite motion, (179.6) bounds $|y'-y|$ by a fixed multiple of $(1+Z_i)/W$, so the same expression is at most that order. Combining with (179.6) gives

$$
0\ge\frac{\Gamma\ell}{W}+\Phi_i(y')-\Phi_i(y)-O((1+Z_i)/W).
\tag{179.7}
$$

Every constant here is independent of width, horizon and piece. An acyclic critical component is a singleton without a critical loop, so its internal pieces have length zero.

Let $k$ count noncritical edges and let $a$ count critical components. Between two noncritical edges the critical path crosses at most $a-1$ components. The split edges and internal pieces therefore number $O(k+1)$. Sum (179.7) and the horizontal inequalities, charging the extra $\Gamma/W$ for each split edge to the error. The potentials telescope, giving a fixed $K_1$ with

$$
C\ge\frac{\Gamma n}{W}+\Phi_{i_n}(y_n)-\Phi_{i_0}(y_0)-\frac{K_1(k+1+Z)}{W}.
\tag{179.8}
$$

There is a positive slack edge, since otherwise the whole strongly connected Alice graph would be one critical component containing both cycle signs. Let $c_0>0$ be the least positive slack. For $L=C+\delta Z$ we have $k\le L/c_0$ and $Z\le L/\delta$. Boundedness of $\Phi$ now yields a fixed $K_2\ge0$ and fixed $K_3\ge0$ such that, for $W\ge1$,

$$
(1+K_2/W)L\ge\Gamma n/W-K_3.
\tag{179.9}
$$

Taking the maximum literal score and then $n\to\infty$ at fixed $W$ removes $B_R$ and $K_3$. Thus the width-independent constants give the coefficient itself through

$$
\Lambda-V_R\ge\frac{\Gamma}{W+K_2}
=\frac{\Gamma}{W}-\frac{\Gamma K_2}{W(W+K_2)}.
\tag{179.10}
$$

For the reverse bound choose a minimizing cycle $D$ and rotate it to start with a traversal. For every traversal in component $i$ choose a physical simple cycle attaining $\mu_i$, rooted at a fixed vertex. Realize the horizontal edges by their indicated original Alice edges, inserting fixed directed critical paths inside each component to join the required endpoints and roots. These insertions have zero slack. Include one fixed initial path from the prescribed Alice start. All connector shifts and chosen-cycle prefix shifts have bounds independent of $R$.

Choose a fixed margin $M$ greater than the absolute connector-shift bounds plus all chosen-cycle prefix-shift bounds, all $|d_i|$, and one, where $d_i\ne0$ is a chosen cycle's total shift. The initial connector ends at $x=O(1)$. At a positive traversal repeat its cycle the greatest nonnegative number of times whose endpoint is at most $R-M$. At a negative traversal repeat the greatest number whose endpoint is at least $-R+M$. For all sufficiently large widths these targets lie ahead. The endpoint differs from the target by less than $|d_i|$. The margin keeps every intermediate cycle and connector step within the physical band, so all steps are uncut.

Traversal directions alternate because horizontal edges preserve level. After the first traversal each traversal starts within a fixed distance of the opposite boundary. Its length is therefore $W/\mu_i+O(1)$. After the first circuit every circuit has length $Wb(D)+O(1)$ and exactly $c(D)$ slack, with errors uniform over circuits and widths. The initial circuit and unfinished final circuit have bounded contributions at each fixed width. For a fixed $K_4\ge0$ the resulting schedule and (179.4) give, at all sufficiently large $W$,

$$
\Lambda-V_R\le\frac{c(D)}{Wb(D)-K_4}
=\frac{\Gamma}{W}+O(W^{-2}).
\tag{179.11}
$$

The repetition counts use the deterministic mathematical prefix row, which is determined in advance by Alice's word and the initial zero row. They require no observation of Bob's chosen walk. Equations (179.10)–(179.11) prove the asserted expansion and legal offline attainment to that accuracy. $\square$

*Illustrative ring.* Take four Alice vertices in a directed ring, each with one loop. The loop shifts alternate $+1,-1,+1,-1$, with $t_e=0$, and each ring edge has $d_e=0$, $t_e=-1$. Alice is primitive. Choose $h=0$, $\Lambda=0$ and $U=0$. The four loops are the critical components, all have $\mu_i=1$, and each ring edge has slack one. A circuit traversing at all four vertices has cost four and benefit four. Any positive-benefit cycle needs at least one ring edge between consecutive traversals, giving $\Gamma=1$. Traversing at only one opposite-sign pair requires at least one full ring per two traversals and has ratio at least two. Thus restricting the coefficient to two components would give the wrong answer.

For integer $R\ge1$ the physical differences are integers and the exact value in this example is

$$
V_R=-\frac1{2R+1}.
\tag{179.12}
$$

Between consecutive ring edges there are at most $2R$ uncut loops. Every clipped loop loses $1/2$ in mean. If a word has $k$ ring edges and $s$ clipped loops, then $n\le(2R+1)k+s+2R$ and its mean loss is $k+s/2\ge(n-2R)/(2R+1)$. The terminal correction is bounded at fixed radius, proving the upper value bound. From zero first reach the boundary in the starting loop's direction. Thereafter take a ring edge, traverse the full width at its new vertex, and repeat. Each $2R+1$ steps cost exactly one in mean. This gives the reverse bound with both Bob endpoints free.

The owner proof `radius-proof.txt` and exact replay `radius-replay.py` are retained in `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/crossdomain-dec07-round45/`. Their SHA-256 hashes are `2e1dad206aedbebffc78d0cbb204bf40c600fda4885d5fac3daa182547745dbe` and `f4e377c1b50d3bcfd8b3512a9920dd9f2e1eab5e423cdaf4951cc4e6a190a1a8`. The scratch numbering 99 and 99.1 is published here as 179 and 179.1. The replay uses twice the physical matrices to keep integer rows and divides the attained rate by two. It checks 1,280 Alice words and 655,360 complete Bob walks at radii $1,2,3,5,12$, and obtains the rates $-1/3,-1/5,-1/7,-1/11,-1/25$.

This repo-derived ordinary proof refines the predecessor's separated-component asymptotic. One Codex implementation writer independently checked the supplied argument, its potential sign, uniform error accounting, physical construction and endpoint normalization using the local `theory-volume-template` and `codex-theory-ingest` skills. The replay is finite corroboration of the ring example. Unrestricted field membership and exact finite-radius values for the general separated class remain outstanding. No Lean or kernel verification is claimed. The offline game and original exact-value question retain Meyerovitch and Young's attribution. [Original equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [Continuation I §97](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

## 追加锚（本行以下为增补区）
