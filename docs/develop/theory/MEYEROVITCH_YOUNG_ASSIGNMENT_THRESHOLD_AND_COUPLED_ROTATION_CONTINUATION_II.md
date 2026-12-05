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
