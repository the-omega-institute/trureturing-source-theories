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
