# Exact biased star-support bit and qubit random access

<a id="generic-v1"></a>

December 29, 2026. This note extends Wenlin Zhang's [one-hidden-instruction scoring control](https://github.com/the-omega-institute/ternion-field-transformer/issues/18#issuecomment-8176821888), which gives the two TFT endpoint comparisons and proves the effect bound used below. The pinned generator and label law are [wave5_benchmark.py](https://github.com/the-omega-institute/ternion-field-transformer/blob/19d995e7fcbd3d853839b7638287472c30c8a624/tft/wave5_benchmark.py#L181-L203), blob b584cf56024fac0d89a6b1e1b21861fc6c3a9506. The more general setting of biased random access codes is studied in [Biased Random Access Codes, arXiv:2302.08494](https://arxiv.org/abs/2302.08494). Here we settle the star-shaped support family, not a general biased RAC. No priority claim about the entire literature is made.

## 1. Model and exact optima

Let the two registers have labels $0,1,\ldots,m$ and $0,1,\ldots,n$, where $m,n\ge1$. The joint truth has weight $d\ge0$ at $(0,0)$ and weight one at each $(i,0)$ and $(0,j)$ for $1\le i\le m$, $1\le j\le n$. Set $N=m+n$. An encoder knows the pair and sends either one classical bit or one qubit, without preshared entanglement, side channels or input replay. A fair independently chosen query requests one register. Define the unnormalized score as the sum over both queries and over weighted truth pairs; accuracy is score divided by $2(d+N)$. Shared randomness independent of the truth does not improve an average optimum, by conditioning.

**Theorem 1 (complete biased star-support curve).** The exact classical bit score is

$$B(d)=N+d+\max(2,d+1).$$

The exact qubit score is

$$Q(d)=\begin{cases}N+d+\sqrt{d^2+4},&0\le d\le 3/2,\\N+2d+1,&d\ge3/2.\end{cases}$$

There is a strict advantage exactly when $0<d<3/2$, or equivalently when $0<\Pr[(0,0)]<3/(2N+3)$. In the TFT control, $m=n=4$, so the threshold is $3/19$. The actual pre-deduplication conditional weight $d=8$ has no advantage. The equal-outcome comparison corresponds to $d=1$.

## 2. Classical proof

A deterministic two-message decoder produces two ordered label pairs. Each truth scores at most one plus its indicator of possible double correctness. At most two truths can be double-correct. If the center is double-correct, the total is at most $N+2d+1$; if it is not, at most $N+d+2$. The pairs $(0,0),(1,0)$ attain the first bound, and $(1,0),(0,1)$ attain the second (the center and each other arm truth have one correct readout). Random encoders or decoders cannot improve over deterministic extreme strategies. Thus the maximum of the two bounds is exact.

## 3. Reduction of arbitrary qubit POVMs

Write $P,Q$ for the two default effects and $R_i,S_j$ for the nondefault effects, so $\sum_i R_i=I-P$, $\sum_j S_j=I-Q$. For a fixed pair of measurements the optimum over each truth's encoding state is the largest eigenvalue of its two correct effects' sum. Define $p=\operatorname{tr}P,q=\operatorname{tr}Q,s=p+q,k=\operatorname{tr}(PQ)$, and $a=(\|P+Q\|-1)_+$; $0\le a\le1$.

For effects $E,F$, the norm of $E+F$ is bounded by $1+\sqrt{\operatorname{tr}(EF)}$: write the block Gram of the two positive square roots, bound its diagonal by identity and its off-diagonal operator norm by Hilbert-Schmidt norm. If $r=\operatorname{tr}F<1$, then $F/r\le I$ and convexity with the zero effect gives the stronger bound $1+\sqrt{r\operatorname{tr}(EF)}$. For $r\ge1$ this stronger displayed bound also follows from the first one, and $r=0$ is immediate. Applying this to all the nondefault arms and using Cauchy gives their total at most $N+L$, where

$$
\begin{aligned}
L&=\sqrt{(2-p)(q-k)}+\sqrt{(2-q)(p-k)},\\
L^2&\le(4-s)(s-2k).
\end{aligned}
$$

The center is at most $1+a$, and the same block Gram bound yields $k\ge a^2$. Thus every strategy has score at most $N+d+da+L$. The number of nondefault labels only enters as the additive baseline $N$.

## 4. Sharp scalar upper envelope

If $s\le2$, substitute $k\ge a^2$; the quadratic $(4-s)(s-2a^2)$ increases for $s\le2$, giving $L\le2\sqrt{1-a^2}$. If $a=0$, necessarily $P+Q\le I$, so $s\le2$.

Otherwise let $s=2+t>2$. The four eigenvalues of $P,Q$ are in $[0,1]$, and their square sum is at most $2+t^2$ by convexity (for $1\le t\le2$ the sharper endpoint maximum $3+(t-1)^2$ is no larger). The eigenvalues of $P+Q$ are $1+a$ and $1+t-a$. Comparing traces of squares gives $k\ge a^2+(1-a)t$. Hence

$$L^2\le (2-t)\bigl(2(1-a^2)+(2a-1)t\bigr)
=4(1-a^2)+2(a^2+2a-2)t-(2a-1)t^2.$$

For $a\le1/2$ both nonnegative factors do not increase as $t$ increases from zero. For $1/2\le a\le\sqrt3-1$, the two correction terms are nonpositive. This yields $da+L\le\sqrt{d^2+4}$ by Cauchy throughout the low-$a$ range.

For $\sqrt3-1\le a\le1$, maximize the last quadratic over real $t$:

$$L^2\le4(1-a^2)+\frac{(a^2+2a-2)^2}{2a-1}\le\frac{(5-3a)^2}{4}.$$

The second inequality after multiplying by $4(2a-1)>0$ has slack exactly $(1-a)(4a^3-30a^2+55a-25)$. The cubic is $43/250$ at $a=7/10$ and increases from there to 1 since its derivative is at least 7. Thus the slack is nonnegative. For $0\le d\le3/2$, since $a\ge\sqrt3-1>3/5$,

$$da+L\le5/2+(d-3/2)a\le 8/5+3d/5\le\sqrt{d^2+4},$$

with the last inequality from the unit vector $(3/5,4/5)$. This establishes the sharp upper bound on the entire range. At $d=3/2$ it equals $N+2d+1$; for larger $d$ every strategy's score grows by at most twice the increment of $d$ (center score at most two), giving the second branch without any further optimization.

## 5. Attainment and interpretation

Choose real rank-one default projectors $P,Q$ with unit-vector overlap $a=d/\sqrt{d^2+4}$. Give one nondefault label on each arm the complementary projection and every other nondefault label the zero effect. The center score is $1+a$. Each selected arm truth scores $1+\sqrt{1-a^2}$, and every other arm truth scores one. A maximizing eigenstate exists for each truth. The weighted score is $N+d+da+2\sqrt{1-a^2}=N+d+\sqrt{d^2+4}$. For $d\ge3/2$ use the attaining classical strategy with orthogonal quantum states. At $d=0$ both optima coincide, as at and beyond $3/2$. For $0<d<1$, $\sqrt{d^2+4}>2$; for $1\le d<3/2$, $d^2+4>(d+1)^2$. This proves the stated exact strict-advantage region.

This establishes a resource threshold in an ideal fixed-position mathematical model. Changing the default frequency is a controlled reweighting, not changing the benchmark data. No held-out samples, trained weights, A2/B GPU plan, actual device performance, multi-position memory bound or Lean verification are claimed. The actual TFT pre-dedup and equal-weight endpoints are credited to Wenlin's source comment; the continuous curve and its arbitrary star sizes are the extension.

## 追加锚（本行以下为增补区）
