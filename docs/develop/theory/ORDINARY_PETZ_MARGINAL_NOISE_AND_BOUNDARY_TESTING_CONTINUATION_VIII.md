# Ordinary Petz marginal noise and boundary testing — continuation VIII

> **Permanent source contract.** The atomizer is `generic-v1`. This
> manuscript is a reference input containing ordinary mathematical
> proofs and finite exact arithmetic. Formalization and freezing are
> recorded in the main repository. Once published, its existing text
> and numbering remain fixed; additions and corrections follow the
> final append anchor in new numbered sections.

This volume follows [Continuation VII, §§602–611](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VII.md#602-appendix--exact-common-reverse-radius-of-noncommuting-ternary-rare-marks),
read at Theory revision
[`d7a48df80784cf71d816318ab25a4ad7bf816ed2`](https://github.com/the-omega-institute/trureturing-source-theories/blob/d7a48df80784cf71d816318ab25a4ad7bf816ed2/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VII.md).
The predecessor has 4,997 lines, so the threshold proof begins here
at §612. It sharpens the high-range condition in §609 into a unique
threshold and transports both thresholds from finite copy number to
the Poisson experiment. Its physical labels, reverse-channel
quantifier and error normalization are exactly those of §602.

## 612. Physical experiment and strict threshold coefficients

The retained and environmental spaces are $B=\mathbb C^2$ and
$E=\mathbb C^3$, in the order $B\otimes E$. The forward channel,
reference and three marked environmental states are

$$
\begin{gathered}
T=\operatorname{Tr}_E,\qquad \tau=I_3/3,\qquad
\sigma_B=\operatorname{diag}(2/3,1/3),\qquad
\sigma=\sigma_B\otimes\tau,\\
\omega=e^{2\pi i/3},\qquad
\psi_j=(|0\rangle+\omega^j|1\rangle)/\sqrt2,\qquad
P_j=|\psi_j\rangle\langle\psi_j|,\quad j=0,1,2.
\tag{612.1}
\end{gathered}
$$

Here $|0\rangle,|1\rangle$ are the first two environmental basis
vectors in the expression for $\psi_j$. For $0<q<1$, keep the
actual joint labels

$$
\rho_j(q)=(1-q)|0\rangle\langle0|_B\otimes\tau
             +q|1\rangle\langle1|_B\otimes P_j.
\tag{612.2}
$$

They are mixed, noncommuting, rank four states on the
six-dimensional joint carrier. The reference is faithful. Their
retained states and ordinary Petz returns are exactly

$$
T\rho_j=P_q=\operatorname{diag}(1-q,q),\qquad
\mathcal R_{\sigma,T}(A)=A\otimes\tau,\qquad
\mathcal R_{\sigma,T}T\rho_j=P_q\otimes\tau.
\tag{612.3}
$$

One unknown label $j$ is held fixed through all $N$ copies. With
HALF trace distance $d(A,B)=\tfrac12\|A-B\|_1$, the unrestricted
common reverse deficiency is

$$
\delta_N(q)=\inf_{\mathcal D\ {\rm CPTP}}\max_{j=0,1,2}
 d\bigl(\rho_j(q)^{\otimes N},\mathcal D(P_q^{\otimes N})\bigr)
 =\min_{W\ {\rm density}}\max_jd(\rho_j(q)^{\otimes N},W).
\tag{612.4}
$$

The channel is common to the labels and may depend on known $N,q$.
Every common density is attainable by a preparation channel. Count
mass can therefore move, as in §603; imposing an output marginal
would instead give the different radius of §608. Replacing the
observed input by $(P_q\otimes\tau)^{\otimes N}$ gives the same
unrestricted radius.

Use the genuine tensor-span spectrum

$$
\begin{gathered}
w_k=\binom Nkq^k(1-q)^{N-k},\qquad
a_{kr}=2^{-k}\!\sum_{\substack{0\le m\le k\\m\equiv r\ (3)}}\binom km,
\qquad S_k=\sum_{r:a_{kr}>0}\sqrt{a_{kr}},\\
m_k=S_k(S_k-3\sqrt{a_{k,\min}}),\qquad b_k=1-m_k
\quad(k\ge2),\qquad a_{k,\min}=\min_{r=0,1,2}a_{kr}.
\tag{612.5}
\end{gathered}
$$

In particular $S_0=1,S_1=\sqrt2$. For $k\ge2$, all three
weights are positive, sum to one and lie in $[1/4,1/2]$.

**Lemma 612.1 (strict coefficient bounds).** For every integer
$k\ge2$,

$$
0<m_k\le3-\frac{3\sqrt3}{2}<\frac12,
\qquad \frac12<b_k<1.
\tag{612.6}
$$

Proof. The bounds in (603.7) give $3/2\le S_k\le\sqrt3$ and
$\sqrt{a_{k,\min}}\ge1/2$. The function $S(S-3/2)$ increases
on this interval, giving the stated upper bound. For strict
positivity, the cyclic Fourier coefficient is

$$
\sum_{r=0}^2a_{kr}\omega^r
 =2^{-k}\sum_{m=0}^k\binom km\omega^m
 =\left(\frac{1+\omega}{2}\right)^k\ne0.
\tag{612.7}
$$

Equal weights would make this coefficient zero. Thus at least one
weight exceeds the minimum, $S_k>3\sqrt{a_{k,\min}}$, and $m_k>0$.
The inequalities hold for each $k$; a positive lower bound on $m_k$
uniform in $k$ is not asserted. In fact the source formula (609.10)
gives $m_k\to0$.

The exact radius theorem (605.7) writes
$\delta_N=\max_{1/3\le c\le1/2}H_N(c)$ for a concave objective.
Its endpoint data, identification gap and high criterion are

$$
\begin{gathered}
L_N=w_0+2w_1,\qquad
M_N=L_N+\sum_{k=2}^Nw_km_k,\\
H'_N(1/2-)=L_N-1,\qquad H'_N(1/3+)=M_N-1,\\
H_N(1/2)=(1-w_0)/2,\qquad
H_N(1/3)=G_N=\frac13\sum_{k=0}^Nw_k(S_k^2-1),\\
\delta_N=G_N\quad\Longleftrightarrow\quad M_N\le1.
\tag{612.8}
\end{gathered}
$$

Here $G_N$ is the actual optimal uniform-prior three-label classical
identification risk gap in §604. The quantum-action risk gap of
§607 equals $\delta_N$ in every regime. These meanings are kept
distinct throughout this volume.

## 613. Exact finite-copy threshold polynomials and all regimes

**Theorem 613.1 (unique ordered finite thresholds).** For every
integer $N\ge2$, the equations $L_N(q)=1$ and $M_N(q)=1$ have
exactly one root each in $0<q<1$, denoted $q_N^{\rm lo}$ and
$q_N^{\rm hi}$, with

$$
0<q_N^{\rm lo}<q_N^{\rm hi}<1.
\tag{613.1}
$$

For the physical radius (612.4), the low range is exactly
$0<q\le q_N^{\rm lo}$, with $\delta_N=(1-w_0)/2$; the
intermediate range is exactly $q_N^{\rm lo}<q<q_N^{\rm hi}$,
where a maximizing cap is in $(1/3,1/2)$ and
$\delta_N>\max\{G_N,(1-w_0)/2\}$; and the high range is exactly
$q_N^{\rm hi}\le q<1$, with $\delta_N=G_N$.

Proof. Put $x=q/(1-q)>0$. Subtract the total binomial mass from
$M_N$ and then from $L_N$ to obtain the exact sign polynomials

$$
\begin{aligned}
\frac{(1+x)^N}{x}(M_N-1)
 &=N-\sum_{k=2}^Nb_k\binom Nkx^{k-1},\\
\frac{(1+x)^N}{x}(L_N-1)
 &=N-\sum_{k=2}^N\binom Nkx^{k-1}.
\tag{613.2}
\end{aligned}
$$

The multiplier is strictly positive. Each right side decreases
strictly from $N$ to $-\infty$ on $x>0$, since all its sum
coefficients are positive. Thus each has one positive root, with
positive sign below it and negative sign above it. The high
polynomial exceeds the low polynomial strictly at every $x>0$,
because $b_k<1$. At the low root the high polynomial is positive,
so its unique root is larger. The increasing bijection
$q=x/(1+x)$ proves (613.1).

Use (612.8) and the attaining endpoint/interior centers of §606.
When $L_N\ge1$, concavity makes $c=1/2$ maximizing. Conversely,
if $L_N<1$, the negative left derivative at $1/2$ implies that
some smaller cap has strictly larger objective, so the low value
cannot persist outside its stated interval. The high equality
criterion is the last line of (612.8). When $L_N<1<M_N$, both
endpoints are strictly suboptimal; a maximum lies in the interior.
The signs from (613.2) give exactly the three intervals, including
the specified equality endpoints.

For $N=1$, $L_1=M_1=1+q>1$ and $\delta_1=q/2$ throughout
$0<q<1$; neither positive threshold exists. For $N=0$ the
experiment has a single common zero-copy state and radius zero,
and neither equation singles out a positive threshold. The
unmarked point $q=0$ is excluded from the theorem: both equations
hold there, but it is removed by the factor $x$ in (613.2).

As an exact normalization check, $a_2=(1/4,1/2,1/4)$ gives
$m_2=\sqrt2/4$ and $b_2=1-\sqrt2/4$. Hence (613.2) yields

$$
q_2^{\rm lo}=\frac23,\qquad
q_2^{\rm hi}=\frac8{12-\sqrt2},
\tag{613.3}
$$

in agreement with (607.6). All thresholds in this section refer
to the unrestricted common reverse with the same three labels.

## 614. The unique sharp Poisson threshold

Let $p_k(\lambda)=e^{-\lambda}\lambda^k/k!$ for $\lambda>0$.
Use the limiting radius $\delta(\lambda)$ and identification gap
$G(\lambda)$ from (609.2). Write

$$
L(\lambda)=p_0+2p_1,\qquad
M(\lambda)=L(\lambda)+\sum_{k=2}^\infty p_km_k,
\qquad
A(x)=\sum_{k=2}^\infty b_k\frac{x^{k-1}}{k!}.
\tag{614.1}
$$

**Theorem 614.1 (sharp ordered Poisson regimes).** The positive
solution $\lambda_{\rm lo}$ of $e^\lambda=1+2\lambda$ is unique.
There is exactly one $\lambda_{\rm hi}>0$ with
$A(\lambda_{\rm hi})=1$, and
$\lambda_{\rm lo}<\lambda_{\rm hi}$. The exact Poisson regimes are

$$
\begin{array}{c|c}
0<\lambda\le\lambda_{\rm lo}
 &\delta(\lambda)=(1-e^{-\lambda})/2\\
\lambda_{\rm lo}<\lambda<\lambda_{\rm hi}
 &\delta(\lambda)>\max\{G(\lambda),(1-e^{-\lambda})/2\}\\
\lambda\ge\lambda_{\rm hi}
 &\delta(\lambda)=G(\lambda).
\end{array}
\tag{614.2}
$$

In the middle interval a maximizing cap is interior. Equality
with $G$ holds exactly on the high half-line.

Proof. The coefficient bounds (612.6) give absolute local uniform
convergence of the series and of each derivative. On $x\ge0$,
$A(0)=0$ and $A'(x)\ge b_2/2>0$. Its $k=2$ term alone tends
to infinity. Continuity and strict increase give one positive root
at level one. Direct subtraction of the total Poisson mass gives

$$
\begin{aligned}
\frac{e^\lambda}{\lambda}(M(\lambda)-1)&=1-A(\lambda),\\
\frac{e^\lambda}{\lambda}(L(\lambda)-1)&=1-A_1(\lambda),\qquad
A_1(x)=\sum_{k=2}^\infty\frac{x^{k-1}}{k!}
       =\frac{e^x-1-x}{x}\quad(x>0).
\tag{614.3}
\end{aligned}
$$

The removable value is $A_1(0)=0$. The same strict-increase
argument gives a unique positive solution $A_1(x)=1$, which is
$e^x=1+2x$. The zero solution of the latter exponential equation
is not a positive boundary. Since $A(x)<A_1(x)$ for every $x>0$,
$A(\lambda_{\rm lo})<1$ and
$\lambda_{\rm hi}>\lambda_{\rm lo}$.

The endpoint derivatives in §609 are $M(\lambda)-1$ at $1/3+$
and $L(\lambda)-1$ at $1/2-$. They can be passed through the
Poisson sum using the source bound $0\le f'_k\le3$.
Consequently (614.3), concavity and the strict endpoint-derivative
arguments used in §613 prove all signs and strict value
inequalities in (614.2). The centers in §609 attain the endpoint
and interior values, including equality at either threshold.

Thus the high condition (609.3) has a unique positive boundary.
The sufficient range $\lambda\ge2$ in (609.6) remains valid but
is sharpened by (614.2) and the rational enclosure in §616.

## 615. Monotone scaled odds and a uniform first finite-copy correction

Use either coefficient sequence $c_k=1$ (low) or $c_k=b_k$ (high),
and write

$$
\begin{gathered}
A_c(x)=\sum_{k=2}^\infty c_k\frac{x^{k-1}}{k!},\qquad
A_c(\lambda_c)=1,\\
q_{N,c}=q_N^{\rm lo}\text{ or }q_N^{\rm hi},\qquad
\xi_{N,c}=\frac{Nq_{N,c}}{1-q_{N,c}}\quad(N\ge2).
\tag{615.1}
\end{gathered}
$$

**Theorem 615.1 (monotone transport and first correction).** For
each of the two boundaries, $\xi_{N,c}$ decreases strictly to
$\lambda_c$ as $N\to\infty$. Moreover

$$
\begin{aligned}
\xi_{N,c}
 &=\lambda_c+\frac{\alpha_c}{N}+O(N^{-2}),\\
Nq_{N,c}
 &=\lambda_c+\frac{\alpha_c-\lambda_c^2}{N}+O(N^{-2}),\\
\alpha_c
 &=\lambda_c+\frac{\lambda_c^2 A_c''(\lambda_c)}
                         {2A_c'(\lambda_c)}.
\tag{615.2}
\end{aligned}
$$

The remainder constants may be chosen simultaneously for the low
and high boundaries. The objective expansion used below is uniform
on every bounded nonnegative scaled-odds interval.

Proof. Substituting $x=\xi/N$ into (613.2) and dividing by $N$
shows that the exact finite boundary is $A_{N,c}(\xi)=1$, where

$$
A_{N,c}(\xi)=\sum_{k=2}^N c_k\frac{\xi^{k-1}}{k!}P_{N,k},
\qquad P_{N,k}=\prod_{j=0}^{k-1}(1-j/N).
\tag{615.3}
$$

For $k>N$ set $P_{N,k}=0$. For each $k\ge2$ its nonzero
coefficient increases as $N$ increases, while remaining strictly
less than its limiting value one. The $k=2$ coefficient increases
strictly at every $N\ge2$. Thus for every $\xi>0$,

$$
A_{N,c}(\xi)<A_{N+1,c}(\xi)<A_c(\xi).
\tag{615.4}
$$

Each function is strictly increasing in $\xi$, so its level-one
root decreases strictly and stays above $\lambda_c$. Dominated
convergence gives $A_{N,c}(\xi)\to A_c(\xi)$ at each fixed
$\xi$. If $\xi>\lambda_c$, its limiting value exceeds one, so
the finite roots eventually lie below $\xi$. This proves the
claimed convergence without a numerical root selection.

For a uniform error bound, put $s=k(k-1)/(2N)$. If $k\le N$,
view the factors in $P_{N,k}$ as complements of independent events
of probabilities $j/N$. The union bound and its second Bonferroni
bound give

$$
0\le P_{N,k}-(1-s)
 \le\sum_{0\le i<j\le k-1}\frac{ij}{N^2}\le\frac{s^2}{2}.
\tag{615.5}
$$

If $k>N$, then $s\ge1$, and the extended product obeys the same
bound, since $0-(1-s)=s-1\le s^2/2$. Therefore, for every
$R>0$, every $N\ge2$ and $0\le\xi\le R$,

$$
\begin{gathered}
A_{N,c}(\xi)=A_c(\xi)-\frac{B_c(\xi)}N+E_{N,c}(\xi),\\
B_c(\xi)=\xi A_c'(\xi)+\tfrac12\xi^2A_c''(\xi),\qquad
0\le E_{N,c}(\xi)\le\frac{C_R}{N^2},\\
C_R=\frac18\sum_{k=2}^\infty
             k^2(k-1)^2\frac{R^{k-1}}{k!}
    =\frac{e^R}{8}(R^3+4R^2+2R).
\tag{615.6}
\end{gathered}
$$

Here $c_k\le1$ controls the error uniformly for both sequences.
The derivative identity follows because
$(k-1)(k-2)+2(k-1)=k(k-1)$. In particular the correction has
the factor $k(k-1)$ belonging to a falling factorial of length
$k$, even though the monomial has degree $k-1$.

For completeness, explicit common bounds also give uniformity
after moving the root. Set

$$
\begin{gathered}
a_* = b_2/2>0,\qquad R=4/b_2,\qquad
D=B_1(R)/a_*,\\
K=\frac{\tfrac12A_1''(R)D^2+B_1'(R)D+C_R}{a_*},\qquad
B_1(x)=xA_1'(x)+\tfrac12x^2A_1''(x).
\tag{615.7}
\end{gathered}
$$

Both roots at $N=2$ are $4/c_2\le R$ by (615.3), so
$\lambda_c<\xi_{N,c}\le R$ for every $N\ge2$. The series have
nonnegative coefficients and $A_c'(x)\ge a_*$. At a finite root,
(615.6) gives

$$
0\le A_c(\xi_{N,c})-A_c(\lambda_c)
   =\frac{B_c(\xi_{N,c})}N-E_{N,c}(\xi_{N,c})
   \le\frac{B_1(R)}N.
\tag{615.8}
$$

The mean value theorem yields
$0<\xi_{N,c}-\lambda_c\le D/N$. Taylor expansion of $A_c$,
the bound $A_c''\le A_1''(R)$ and the mean value bound
$|B_c(\xi)-B_c(\lambda_c)|\le B_1'(R)|\xi-\lambda_c|$
then give the concrete estimate

$$
\left|\xi_{N,c}-\lambda_c-\frac{\alpha_c}{N}\right|
\le\frac K{N^2}\quad(N\ge2).
\tag{615.9}
$$

Finally, the exact identity

$$
Nq_{N,c}=\frac{\xi_{N,c}}{1+\xi_{N,c}/N}
 =\xi_{N,c}-\frac{\xi_{N,c}^2}N
  +\frac{\xi_{N,c}^3}{N^2(1+\xi_{N,c}/N)}
\tag{615.10}
$$

and $|\xi_{N,c}^2-\lambda_c^2|\le2RD/N$ show that the second
remainder in (615.2) is at most $(K+2RD+R^3)/N^2$ in absolute
value. This proves both corrections with common constants.

The decreasing quantity in this theorem is $Nq/(1-q)$ at the
boundary. No monotonicity of the unscaled odds or of $Nq$ is
needed. If a physical sequence has $Nq\to\lambda>\lambda_{\rm hi}$,
then it eventually lies in the finite high range and hence has
$\delta_N=G_N$ exactly. At $\lambda=\lambda_{\rm hi}$ the
limiting equality $\delta=G$ holds, but convergence to this
intensity alone does not force eventual finite high membership;
the finite boundary and its correction still determine that issue.

## 616. Exact rational enclosure of the high threshold

**Proposition 616.1 (certified rational bracket).** The unique
positive high threshold satisfies

$$
\frac{1599043}{10^6}<\lambda_{\rm hi}<\frac{1599044}{10^6}.
\tag{616.1}
$$

Proof. For a rational $a\ge0$, put $D=10^{28}$ and
$s=\lfloor\sqrt{\lfloor D^2a\rfloor}\rfloor$. Squaring gives
$s/D\le\sqrt a<(s+1)/D$. Compute the exact weights by
$a_{0}=(1,0,0)$ and
$a_{k+1,r}=(a_{kr}+a_{k,r-1})/2$. For $2\le k\le24$, sum
the radical intervals to enclose $S_k$, and separately enclose
$\sqrt{a_{k,\min}}$. If the resulting endpoints are
$S_-\le S_k\le S_+$ and $t_-\le\sqrt{a_{k,\min}}\le t_+$,
then both factors in $m_k$ are nonnegative, and

$$
S_-\max(0,S_--3t_+)\le m_k\le S_+(S_+-3t_-).
\tag{616.2}
$$

Subtracting from one encloses $b_k$. At either endpoint $x$ in
(616.1), positivity and $b_k<1$ bound the omitted tail by

$$
0\le\sum_{k=25}^\infty b_k\frac{x^{k-1}}{k!}
\le\frac{x^{24}}{25!}\frac1{1-x/26}.
\tag{616.3}
$$

Indeed successive majorant terms have ratio $x/(k+1)\le x/26<1$.
The following standard-library certificate implements (616.2)–(616.3)
with rational arithmetic only. It is the supplied `certify.py`
calculation with assertions added for both reported sign margins
and a final success sentinel.

```python
from fractions import Fraction as F
from math import isqrt, factorial

SCALE = 10**28
CUTOFF = 24

def sqrt_interval(x: F):
    lower_integer = isqrt((x.numerator * SCALE**2) // x.denominator)
    return F(lower_integer, SCALE), F(lower_integer + 1, SCALE)

def coefficient_intervals():
    weights = [F(1), F(0), F(0)]
    for k in range(1, CUTOFF + 1):
        weights = [(weights[r] + weights[(r-1) % 3])/2 for r in range(3)]
        if k < 2:
            continue
        low_sum = sum(sqrt_interval(x)[0] for x in weights)
        high_sum = sum(sqrt_interval(x)[1] for x in weights)
        low_min, high_min = sqrt_interval(min(weights))
        low_m = low_sum * max(F(0), low_sum - 3*high_min)
        high_m = high_sum * (high_sum - 3*low_min)
        yield k, F(1) - high_m, F(1) - low_m

def bound(x):
    assert 0 < x < CUTOFF + 2
    lower = upper = F(0)
    for k, blo, bhi in coefficient_intervals():
        factor = x**(k-1) / factorial(k)
        lower += blo * factor
        upper += bhi * factor
    first_omitted = x**CUTOFF / factorial(CUTOFF+1)
    upper += first_omitted/(1-x/(CUTOFF+2))
    return lower, upper

a, b = F(1599043, 1000000), F(1599044, 1000000)
bounds_a, bounds_b = bound(a), bound(b)
assert bounds_a[1] < 1 < bounds_b[0]
assert 1-bounds_a[1] > F(1, 10**7)
assert bounds_b[0]-1 > F(1, 10**10)
print("Certified strict bracket:", a, "< lambda_hi <", b)
print("ALL_FINITE_CHECKS_PASSED")
```

Thus the upper bound at the left endpoint is less than $1-10^{-7}$,
while the lower bound at the right exceeds $1+10^{-10}$. Strict
increase of $A$, proved in §614, turns these two exact signs into
(616.1); finite sampling is not used to prove uniqueness.

An independent exact check used the direct binomial sums in
(612.5), radical scale $10^{40}$ and cutoff $32$. Each residue
triple has two equal values $u$ and a distinct value $v=1-2u$;
this also follows from (609.10), since $k\pi/3$ is an integral
multiple of $\pi/3$. The independent coefficient formula is

$$
m_k=\begin{cases}
v-2u+\sqrt{uv},&u<v,\\
4u-2v-2\sqrt{uv},&v<u.
\end{cases}
\tag{616.4}
$$

It follows by multiplying
$(2\sqrt u+\sqrt v)(\sqrt v-\sqrt u)$ in the first case and
$(2\sqrt u+\sqrt v)2(\sqrt u-\sqrt v)$ in the second.
Enclosing the single radical by squared rational endpoints and
bounding the tail from $k=33$ gives strict sign margins greater
than $11/10^7$ at the left endpoint and $6/10^{10}$ at the
right. The independent tail majorant is less than $41/10^{32}$
at either endpoint. These are additional rational comparisons;
displayed decimal roots are not needed for the certificate.

## 617. Attribution, repository context and scope of the proof

The threshold construction, sign-polynomial argument, monotone
scaled-odds limit and first-correction formulas are credited to
`crossdomain-dec06-round9/threshold/proof.txt`, titled
“Exact high and low thresholds for the physical rare-trine
collective experiment,” dated 6 December 2026, SHA-256
`5e6647f01cbcd3b1657d1b3ba1417043a3f1bcdecfddd344fb1468a4336b67d9`.
Its accompanying exact rational `certify.py` has SHA-256
`0adbb7b1057706424861d1cfe9614e89593e35ce49c57dc9e33596fc725e9901`.
The supplied text does not name an individual author. This
publication renumbers those assertions and supplies the explicit
uniform bounds (615.6)–(615.10). Formula (616.4) is the independent
reviewer's alternative coefficient calculation. The supplied proof
and certificate were left unchanged.

The physical experiment, quantum count-and-span equivalence,
unrestricted radius formula, attaining centers, collective
identification gap and Poisson limit are prior results of
Continuation VII, §§602–610, published in Theory #551. The inspected
VII blob at the Theory pin in this volume's opening link has
SHA-256
`0d9dafbb11f4ce3f368199f97abe1484b00449ef41d345eaa2d696e4ca583ada`.
Section 611 credits the originating
`crossdomain-dec06-round8/decision/proof.txt`, SHA-256
`5a0f345da2ffd3a1101177d69351b6f6cd3270750522caf70e788588243755e1`.
The present volume uses that exact source theorem. It neither
reattributes its radius construction nor claims to have newly
solved the different recovered-reference experiment discussed
there. The physical predecessor and the distinct older local
recovered-reference calculation retain precisely the attributions
and scope recorded in §611; all eight older volume files remain
unchanged.

The main-library comparison was read at
[`c920f4f2289d2a880b40a23cd9d50e5419afa61e`](https://github.com/the-omega-institute/trureturing/blob/c920f4f2289d2a880b40a23cd9d50e5419afa61e/D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean),
in `D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean`:
`partialTracePetz`, `partialTracePetz_joint`, `traceNorm_joint`
and `refine_entropy_loss`. Those interfaces identify the ordinary
Petz map and block-norm/entropy conventions; they do not constitute
a Lean proof of the threshold theorems in this volume. The source
volume records its own earlier reference pins in §602; the two
read-only comparison pins above specify the context for this
continuation.

The literature status of Lemma 612.1, Theorems 613.1–615.1 and
Proposition 616.1 is `repo-derived`: their proofs use the exact
pinned repository spectrum and radius theorem. No worldwide
priority claim or new external literature attestation is made.
The background literature cited in §611 is not used as an
uninspected premise of these new threshold arguments.

Provenance has three parts. The runner context is
`consensus-rnd:sshx`; the manuscript format uses the repository
`theory-volume-template` skill. The threshold producer is identified
by the source path and digest above; this independent audit and
manuscript edition were performed by a separate Codex worker in
`crossdomain-dec06-round9/threshold-review`. The threshold source
does not establish its producer's model identity, so model-family
diversity is not asserted. The review is serial inspection of a
supplied proof followed by an independent derivation and native
arithmetic, not a blind multi-seat vote. One independent review
was completed; no additional review seats or orchestrator
verification are represented.

The native audit reran the supplied certificate successfully and
independently verified (616.1) by (616.4). Direct combinatorial
residue sums agreed with the recurrence through count $64$.
Separate 80-digit diagnostics reproduced both $N=2$ source
thresholds and checked scaled roots and first corrections at
$N=2,3,4,8,16,32,64,256,1024,4096$. These diagnostics are
distinct from the exact rational sign certificates and do not
prove the all-$N$ or Poisson statements; §§612–615 supply those
proofs. The native command was
`/opt/homebrew/bin/python3.12 -B audit.py`, with exit code zero and
sentinel `ALL_INDEPENDENT_CHECKS_PASSED`.

The fixed-positive-$\eta$ faithful mixture in §610 and a single
reverse uniform over unknown $q$ or $\lambda$ remain outside these
theorems. This volume concerns the pure environmental trine marks
inside the mixed physical labels (612.2), with known $N,q$; it
does not replace them by a surrogate decision model. At every
physical point its actual entropy-loss scale is still
$N\Delta_j=(\log3)Nq$. No Lean/kernel verification, frozen status
or official acceptance is claimed for the new manuscript.

## 追加锚（本行以下为增补区）

## 618. Exact faithful two-copy problem at finite noise

Sections 618–625 continue §§612–617 without changing their pure-mark
theorems, their all-copy threshold results, or the antecedents in
Continuation VII, §§602–611. Here the marked state is literally the
faithful regularization (610.1). We solve its finite-noise problem at
TWO copies. Every statement in §§618–624 holds for every fixed
$0<q<1$ and $0<\eta<1$, unless an endpoint or a smaller noise interval
is expressly specified. There is one unknown label $j$ across both
copies. All distances are HALF trace distance.

Keep the same physical apparatus:

$$
\begin{gathered}
B=\mathbb C^2,\quad E=\mathbb C^3,\quad T=\operatorname{Tr}_E,
\quad \tau=I_3/3,\quad
\sigma=\operatorname{diag}(2/3,1/3)\otimes\tau,\\
\omega=e^{2\pi i/3},\quad
\psi_j=(|0\rangle+\omega^j|1\rangle)/\sqrt2,\quad
P_j=|\psi_j\rangle\langle\psi_j|,\\
Q_j=(1-\eta)P_j+\eta\tau,\qquad
\rho_{j,\eta}(q)=(1-q)|0\rangle\langle0|_B\otimes\tau
                    +q|1\rangle\langle1|_B\otimes Q_j,
\quad j=0,1,2.
\tag{618.1}
\end{gathered}
$$

Write $\rho_j=\rho_{j,\eta}(q)$ within this append. Set

$$
\begin{gathered}
b=\eta/3,\quad t=1-\eta,\quad s=1-b,\quad
a=1-2b=(s+t)/2,\\
h=(s^2-t^2)/4=ab,\quad D=(s^2+t^2)/4,\quad K=st/2,
\quad S=\operatorname{span}\{|0\rangle,|1\rangle\}\subset E.
\tag{618.2}
\end{gathered}
$$

Then $s>t>0$, $a>b>0$, and

$$
Q_j=Q_j^S\oplus b,\qquad
Q_j^S=\frac12\begin{pmatrix}s&t\omega^{-j}\\t\omega^j&s\end{pmatrix}.
\tag{618.3}
$$

The spectra of $Q_j$ and $\rho_j$ are respectively $(a,b,b)$ and
$((1-q)/3,(1-q)/3,(1-q)/3,qa,qb,qb)$. Thus the physical targets
$\rho_j^{\otimes2}$ are faithful of rank $36$. Their commutators
at one copy are $q^2t^2|1\rangle\langle1|_B\otimes[P_j,P_\ell]\ne0$.
The retained law and the ordinary Petz map remain exactly

$$
T\rho_j=P_q=\operatorname{diag}(1-q,q),\qquad
\mathcal R_{\sigma,T}(X)=X\otimes\tau.
\tag{618.4}
$$

Indeed substitution in the ordinary Petz formula cancels the two
$\sigma_B^{-1/2}$ factors against $\sigma_B^{1/2}$ and leaves
$\tau^{1/2}I_E\tau^{1/2}=\tau$. Block relative entropy gives the
actual one-copy loss, with natural logarithms,

$$
\Delta=q[\log3+a\log a+2b\log b],
\qquad \Delta^{(2)}=2\Delta.
\tag{618.5}
$$

For known $q,\eta$, the unrestricted common reverse radius is

$$
\begin{split}
\delta_2(q,\eta)
&=\inf_{\mathcal D\ {\rm CPTP}}\max_j
 d\bigl(\rho_j^{\otimes2},\mathcal D(P_q^{\otimes2})\bigr)\\
&=\min_{W\ {\rm density}}\max_jd(\rho_j^{\otimes2},W).
\end{split}
\tag{618.6}
$$

Here $\mathcal D$ is a single channel, independent of $j$, and may
depend on known $q,\eta$. Every density $W$ is realized by
$X\mapsto\operatorname{Tr}(X)W$. Compactness gives the minimum.
The observed input can equally be $(P_q\otimes\tau)^{\otimes2}$,
the ordinary recovered constant experiment. In (618.6) the output
retained marginal and its count masses are free. The additional
constraint of §608 is imposed separately in §624.

## 619. Physical quantum compression retaining the mixed spin-one block

Define

$$
\begin{gathered}
w_0=(1-q)^2,\quad w_1=2q(1-q),\quad v=q^2,\quad
u=w_1+2bv,\\
\alpha=w_0+bw_1+v(b^2+h),\qquad
m=(3s^2+t^2)/4.
\tag{619.1}
\end{gathered}
$$

Use the orthonormal symmetric basis
$e_0=|00\rangle$, $e_1=(|01\rangle+|10\rangle)/\sqrt2$,
$e_2=|11\rangle$ in $S^{\otimes2}$. The restriction of
$(Q_j^S)^{\otimes2}$ to this spin-one sector is

$$
\begin{gathered}
M_j=U_jM_0U_j^*,\qquad U_j=\operatorname{diag}(1,\omega^j,\omega^{2j}),\\
M_0=\begin{pmatrix}
s^2/4&st/(2\sqrt2)&t^2/4\\
st/(2\sqrt2)&(s^2+t^2)/4&st/(2\sqrt2)\\
t^2/4&st/(2\sqrt2)&s^2/4
\end{pmatrix}.
\tag{619.2}
\end{gathered}
$$

It has eigenvalues $a^2,ab,b^2$ and trace $m$; in particular it is
positive definite, not rank one. The antisymmetric singlet has common
eigenvalue $h$. The remaining environmental flag sectors of $Q_j^{\otimes2}$
are $bQ_j^S$, $bQ_j^S$, and the scalar $b^2$.

**Proposition 619.1 (exact physical equivalence).** On
$\mathbb C\oplus\mathbb C^2\oplus\mathbb C^3$ put

$$
R_j=\alpha\oplus uQ_j^S\oplus vM_j.
\tag{619.3}
$$

There are common CPTP maps $\mathcal C,\mathcal I$, defined on all
inputs, with

$$
\mathcal C(\rho_j^{\otimes2})=R_j,\qquad
\mathcal I(R_j)=\rho_j^{\otimes2}.
\tag{619.4}
$$

Proof. For $\mathcal C$, first pinch the retained $B$-word. On word
$00$, discard both environments to the scalar block. On words $01$
and $10$, discard the unmarked environment, project the marked one
onto $S\oplus\mathbb C|2\rangle$, retain its entire $S$ state in
the qubit block, and send its $|2\rangle$ part to the scalar block.
On word $11$, pinch by both $S/|2\rangle$ flags. Send either one-$S$
sector to the qubit block and $|22\rangle$ to the scalar block. On
$S^{\otimes2}$ measure the symmetric/antisymmetric splitting, retain
the WHOLE symmetric quantum state in (619.2), and send the singlet
to the scalar block. These complete instruments, partial traces and
isometries give a CPTP map. No measurement of the three charge
coordinates of $M_j$ occurs.

For the insertion map, first pinch its three input blocks. On a
unit scalar input, prepare the following positive physical sum
divided by $\alpha$; the word names specify the retained register:

$$
\begin{array}{c|l}
00&w_0\tau\otimes\tau\\
01&q(1-q)b\,\tau\otimes|2\rangle\langle2|\\
10&q(1-q)b\,|2\rangle\langle2|\otimes\tau\\
11&v[b^2|22\rangle\langle22|+h|\mathrm{sing}\rangle\langle\mathrm{sing}|].
\end{array}
\tag{619.5}
$$

Its trace is $\alpha$. On an arbitrary qubit matrix $Y$, inserted
in $S$, use the block map

$$
\begin{array}{c|l}
01&[q(1-q)/u],\tau\otimes Y\\
10&[q(1-q)/u],Y\otimes\tau\\
11&[bv/u](Y\otimes|2\rangle\langle2|+|2\rangle\langle2|\otimes Y).
\end{array}
\tag{619.6}
$$

Its coefficients sum to $(w_1+2bv)/u=1$. Insert an arbitrary spin
matrix $Z$ isometrically into the symmetric sector at word $11$.
This defines a CPTP map on every input. The sector identities above
prove (619.4), literally for the product targets. Furthermore
$\mathcal C\mathcal I$ is the identity on the full block-diagonal
reduced matrix algebra. Finally $h+m=s^2$, $s+b=1$ give
$\alpha+us+vm=1$. $\square$

Contractivity in both directions now gives

$$
\delta_2(q,\eta)=\min_{\Gamma\ {\rm density}}\max_jd(R_j,\Gamma).
\tag{619.7}
$$

For its lower direction compress ANY physical output, including
coherent or entangled outputs. For its upper direction insert a
reduced center. The reduced carrier has dimension six; its use
does not assert a physical loss of rank or support. Both channels
also preserve optimal risks for common decision procedures.

## 620. Complete scalar radius and finite-noise thresholds

Set

$$
\begin{gathered}
A=t(u-vt),\qquad B=vst>0,\\
H(c)=\frac{vt^2}{2}+Ac+B\sqrt{c(1-c)},
\qquad \frac13\le c\le\frac12.
\tag{620.1}
\end{gathered}
$$

**Theorem 620.1 (exact two-copy radius).** With precisely the
physical targets and unrestricted reverse in (618.1), (618.6),

$$
\boxed{\delta_2(q,\eta)=\max_{1/3\le c\le1/2}H(c).}
\tag{620.2}
$$

The value and a maximizing $c$ are as follows:

$$
\begin{array}{c|c|c}
\text{condition}&c&\delta_2\\ \hline
A\ge0&1/2&t(u+vs)/2\\[2pt]
A<0<A+B/(2\sqrt2)&
\frac12\left(1+\frac A{\sqrt{A^2+B^2}}\right)&
\frac12\left(ut+\sqrt{A^2+B^2}\right)\\[2pt]
A+B/(2\sqrt2)\le0&1/3&
ut/3+vt^2/6+vst\sqrt2/3.
\end{array}
\tag{620.3}
$$

Call these low, intermediate and high regimes. The first and third
conditions cannot overlap since $B>0$. Their equality boundaries
are assigned to the displayed endpoints; adjacent formulas agree.
Sections 621–622 prove the radius identity and attaining centers.

For explicit thresholds define

$$
L=1-5\eta/3=t-2b,\qquad
\eta_H=\frac{3(2\sqrt2-1)}{10\sqrt2-1}.
\tag{620.4}
$$

If $3/5\le\eta<1$, every $0<q<1$ is low. If $0<\eta<3/5$, put

$$
q_L(\eta)=\frac2{2+L}.
\tag{620.5}
$$

The low range is exactly $q\le q_L$. If $0<\eta<\eta_H$, put

$$
q_H(\eta)=\frac2{2+L-s/(2\sqrt2)}.
\tag{620.6}
$$

Then $q_L<q_H<1$, the intermediate range is $q_L<q<q_H$, and
the high range is $q\ge q_H$. If $\eta_H\le\eta<3/5$, all
$q_L<q<1$ are intermediate and there is no high point in the open
physical domain. At $\eta=\eta_H$ the high boundary is only $q=1$.

To verify exhaustiveness directly, factor

$$
\begin{split}
A&=qt[2-q(2+L)],\\
A+B/(2\sqrt2)&=qt[2-q(2+L-s/(2\sqrt2))].
\end{split}
\tag{620.7}
$$

The second threshold lies below one exactly when
$L>s/(2\sqrt2)$, equivalent to $\eta<\eta_H$. These facts also
give all stated endpoint inclusions. As $\eta\downarrow0$, the
thresholds recover $2/3$ and $8/(12-\sqrt2)$ of the credited pure
two-copy result; that limit is not a premise of this proof.

## 621. Collective effects against every common physical output

For $c\in[1/3,1/2]$, define

$$
\begin{gathered}
e_c=\sqrt{(1-c)/2}(e_0+e_2)+\sqrt c\,e_1,
\quad o=(e_0-e_2)/\sqrt2,\\
F^{\rm spin}_0(c)=|e_c\rangle\langle e_c|
                         +(3c-1)|o\rangle\langle o|,
\quad F^{\rm spin}_j=U_jF^{\rm spin}_0U_j^*,\\
F_j(c)=c\ \oplus\ c\begin{pmatrix}1&\omega^{-j}\\\omega^j&1\end{pmatrix}
              \ \oplus\ F^{\rm spin}_j(c).
\tag{621.1}
\end{gathered}
$$

The spin eigenvalues are $1,3c-1,0$, the qubit eigenvalues $2c,0$,
and the scalar is $c$, so these are effects. The spin diagonal
entries are all $c$: the endpoint entries are
$(1-c)/2+(3c-1)/2=c$. Averaging the three distinct charge
characters in each block therefore gives the EXACT identity

$$
\frac13\sum_{j=0}^2F_j(c)=cI_6.
\tag{621.2}
$$

In the spin basis $((e_0+e_2)/\sqrt2,e_1,o)$, the matrix $M_0$
is $\begin{pmatrix}D&K\\K&D\end{pmatrix}\oplus h$. Thus

$$
\begin{split}
\operatorname{Tr}(M_jF_j^{\rm spin})
&=D+2K\sqrt{c(1-c)}+h(3c-1)\\
&=t^2/2+3hc+st\sqrt{c(1-c)}.
\end{split}
\tag{621.3}
$$

The qubit score is $c(s+t)$. Using $m-3h=t^2$ and
$\alpha+us+vm=1$ yields

$$
\operatorname{Tr}(F_j(c)R_j)-c=H(c).
\tag{621.4}
$$

For EVERY density $\Gamma$ on the reduced carrier, the effect
variational bound for half trace distance and (621.2) imply

$$
\max_jd(R_j,\Gamma)
\ge\frac13\sum_j\operatorname{Tr}[F_j(c)(R_j-\Gamma)]=H(c).
\tag{621.5}
$$

No diagonality, covariance, or output marginal is assumed here.
The pulled-back physical effects $\widehat F_j=\mathcal C^*F_j$
satisfy $0\le\widehat F_j\le I_{36}$ and
$\frac13\sum_j\widehat F_j=cI_{36}$, since $\mathcal C$ is
trace preserving. They give the same lower bound for ANY physical
density $W$, hence against every common CPTP reverse in (618.6).
The rank-two spin effect for $c>1/3$ is essential; no pure-state
capped-vector optimality statement is being applied to $M_j$.

## 622. Attaining centers, normalization and actual output marginal

**Proposition 622.1 (explicit centers).** Let
$\Gamma_*=\alpha\oplus Y\oplus Z$. The following blocks are
positive and give a density attaining (620.2):

$$
\begin{array}{c|c|c}
\text{regime}&Y&Z\\ \hline
\text{low}&\frac{us+vt^2}{2}I_2&vhI_3\\[2pt]
\text{intermediate}&uaI_2&
\operatorname{diag}(vh,vh+vKR(c),vh)\\[2pt]
\text{high}&uaI_2&
\operatorname{diag}(vh+x,vh+x+vK/\sqrt2,vh+x),
\end{array}
\tag{622.1}
$$

where in the intermediate row $c$ is given by (620.3) and

$$
R(c)=\frac{1-2c}{\sqrt{c(1-c)}},\qquad
x=-\frac{A+vK/\sqrt2}{3}\ge0
\quad\hbox{in the high row}.
\tag{622.2}
$$

Proof. Positivity follows from $h>0$, $R(c)\ge0$, and the high
condition. The DIFFERENCE must be treated as one traceless matrix:
its individual qubit and spin blocks generally have nonzero trace.

For the low row,
$\operatorname{Tr}\Gamma_*=\alpha+us+vt^2+3vh=1$.
The eigenvalues of $uQ_0^S-Y$ are

$$
A/2,\qquad -(ut+vt^2)/2.
\tag{622.3}
$$

The spin odd difference is zero; its even difference is
$\begin{pmatrix}vt^2/2&vK\\vK&vt^2/2\end{pmatrix}$, with
eigenvalues $vt(t+s)/2>0$ and $vt(t-s)/2<0$. The total positive
trace is $A/2+vt(t+s)/2=t(u+vs)/2=H(1/2)$.

For the intermediate row,

$$
H'(c)=A+vKR(c)=0,\qquad
\operatorname{Tr}\Gamma_*=1+A+vKR(c)=1.
\tag{622.4}
$$

The qubit difference has eigenvalues $0,-ut$ and the spin odd
difference is zero. Its even difference is

$$
\begin{pmatrix}vt^2/2&vK\\vK&vt^2/2-vKR(c)\end{pmatrix}.
\tag{622.5}
$$

The vector $(\sqrt{1-c},\sqrt c)$ has eigenvalue
$\lambda_+=vt^2/2+vK\sqrt{c/(1-c)}>0$. The other eigenvalue
is $vt^2/2-vK\sqrt{(1-c)/c}<0$, because $s>t$ and $c\le1/2$.
Stationarity in (622.4) gives $\lambda_+=H(c)$.

For the high row, the trace before the three added $x$ entries is
$1+A+vK/\sqrt2$, so (622.2) normalizes it exactly. The qubit
eigenvalues remain $0,-ut$; the spin odd difference is $-x$ and
the even eigenvalues are

$$
\begin{split}
\lambda_+&=vt^2/2+vK/\sqrt2-x=H(1/3)>0,\\
\lambda_-&=vt^2/2-vK\sqrt2-x<0.
\end{split}
\tag{622.6}
$$

The positive sign also follows from the positive high expression
in (620.3). In every row the total difference is traceless, hence
its half trace norm is its total positive trace. Covariance gives
the same distance for all labels. Together with (621.5), this proves
attainment and (620.2).

Finally $B\sqrt{c(1-c)}$ is strictly concave, and

$$
H'(1/2)=A,\qquad H'(1/3)=A+B/(2\sqrt2).
\tag{622.7}
$$

These endpoint derivatives and the stationary equation give exactly
(620.3). The intermediate maximum value follows by maximizing
$Ac+B\sqrt{c(1-c)}$ and using $vt^2+A=ut$.
At $A=0$, the low and intermediate centers coincide at $c=1/2$;
at $A+B/(2\sqrt2)=0$, the intermediate and high centers coincide
at $c=1/3$, with $x=0$. $\square$

The actual physical optimum and a literal common reverse are

$$
W_*=\mathcal I(\Gamma_*),\qquad
\mathcal D_*(X)=\operatorname{Tr}(X)W_*.
\tag{622.8}
$$

This is a CPTP channel on every input, independent of the unknown
label. Put $p=q(1-q)$ and $z=\operatorname{Tr}Y$. Equations
(619.5)–(619.6) give its retained marginal explicitly:

$$
T^{\otimes2}W_*=
\operatorname{diag}\bigl(w_0,p[b+z/u],p[b+z/u],1-w_0-2p[b+z/u]\bigr).
\tag{622.9}
$$

In the low row $z=us+vt^2$, so each one-mark word has mass
$p(1+vt^2/u)$. In the other two rows $z=u(s+t)$, so each has mass
$p(1+t)$. The target marginal is exactly
$\operatorname{diag}(w_0,p,p,v)$. Thus this particular unrestricted
center redistributes count mass, including when another optimum
preserving the marginal exists.

## 623. Exact ternary identification, binary separation and quantum actions

**Theorem 623.1 (mixed-state identification and strict ternary radius).**
The optimal uniform-prior success probability for the physical joint
experiment and its improvement over the retained or ordinary
recovered constant experiment are

$$
S_{\rm joint}=\frac13+G,\qquad
G=H(1/3)=ut/3+vt^2/6+vst\sqrt2/3,
\qquad S_{\rm retained}=S_{\rm recovered}=\frac13.
\tag{623.1}
$$

The classical identification gap equals $\delta_2$ exactly in the
high regime $A+B/(2\sqrt2)\le0$ and is strictly smaller otherwise.
Every two-label restriction has radius

$$
\beta_2=\frac{\sqrt3\,t}{4}
          \left[u+\frac v2\sqrt{4s^2+t^2}\right],
\qquad \delta_2\ge\frac{t(u+vs)}2>\beta_2.
\tag{623.2}
$$

Proof. At $c=1/3$, the three effects (621.1) sum to the identity.
The spin generator is one third the all-ones matrix; the qubit
generator has the same form in two coordinates. For either positive
real-entry generator $B_0=Q_0^S$ or $M_0$, set
$L_0=\frac13\operatorname{diag}(\text{row sums of }B_0)$.
For every complex vector $x$,

$$
x^*(L_0-B_0/3)x
   =\frac13\sum_{r<s}(B_0)_{rs}|x_r-x_s|^2\ge0.
\tag{623.3}
$$

The diagonal $L_0$ is invariant under label conjugation, so
$L_0\succeq B_j/3$ for all $j$. Include the factors $u,v$ and
scalar $\alpha/3$ to obtain a common majorant $L\succeq R_j/3$.
Every POVM has success at most $\operatorname{Tr}L$. The displayed
POVM attains that trace by the row sums, and (621.4) gives (623.1).
Pulling it back through $\mathcal C$ is a physical collective POVM.
Strict concavity and (622.7) prove the exact equality criterion.

For distinct labels, $d(Q_j^S,Q_\ell^S)=\sqrt3\,t/2$.
The spin difference $M_j-M_\ell$ has eigenvalues $\Lambda,-\Lambda,0$.
For $(j,\ell)=(0,1)$, the antiunitary $U_1\mathfrak C$, where
$\mathfrak C$ is coordinate conjugation applied first, exchanges
the two matrices and takes their difference to its negative;
all other pairs are unitarily equivalent up to sign. With
$f=st/(2\sqrt2)$ and $g=t^2/4$, direct calculation gives

$$
\operatorname{Tr}(M_0-M_1)^2=6(2f^2+g^2),\qquad
\Lambda=\frac{\sqrt3\,t}{4}\sqrt{4s^2+t^2}.
\tag{623.4}
$$

Block additivity gives the full pair distance. The midpoint is a
density attaining half that distance; the triangle inequality gives
the converse for every center. This proves the binary formula.
Multiplying $H(1/2)-\beta_2$ by $4/t$ gives

$$
(2-\sqrt3)u+
v\left[2s-\frac{\sqrt3}{2}\sqrt{4s^2+t^2}\right]>0.
\tag{623.5}
$$

The bracket is positive since
$4s^2-\frac34(4s^2+t^2)=s^2-3t^2/4>0$ by $s>t$.
This proves strict ternary separation at EVERY finite point in the
open physical domain. For equal binary priors the joint error is
$1/2-\beta_2$, whereas a constant experiment has error $1/2$.
$\square$

There is also an exact quantum-action decision problem attaining
the full radius in every regime. Choose a maximizing $c$ in (620.3),
use a density matrix on the reduced carrier as action, and payoff
$\operatorname{Tr}(F_j(c)\,\text{action})$ under uniform $j$.
Every constant action has average payoff $c$ by (621.2), while the
joint experiment can use $\mathcal C$ to attain $c+\delta_2$.
For any competing CPTP action channel $\mathcal K$, compare
$\mathcal K(\rho_j^{\otimes2})$ with $\mathcal K(W_*)$.
Contractivity and the effect bound give

$$
\frac13\sum_j\operatorname{Tr}
 [F_j(c)\mathcal K(\rho_j^{\otimes2})]
\le c+\frac13\sum_jd(\rho_j^{\otimes2},W_*)=c+\delta_2.
\tag{623.6}
$$

Thus the exact quantum-action gap is $\delta_2$. At $c>1/3$ these
effects are not a three-outcome classical POVM; (623.1) is the
separate classical identification assertion.

## 624. Fixed output marginal and a simultaneous reverse for unknown q

Let

$$
\delta_2^{\rm fix}(q,\eta)=
\min_{\substack{W\ {\rm density}\\T^{\otimes2}W=P_q^{\otimes2}}}
                 \max_jd(\rho_j^{\otimes2},W).
\tag{624.1}
$$

Define $d_{\rm mark}(\eta)$ as the radius of the three normalized
environmental targets $Q_j^{\otimes2}$. It is exactly the value
(620.3) with

$$
w_0=w_1=0,\quad v=1,\quad u=2b,\quad\alpha=b^2+h.
\tag{624.2}
$$

This is the continuous endpoint notation $\delta_2(1,\eta)$,
not a claim of joint faithfulness at $q=1$. The conditional marked
states remain faithful on $E^{\otimes2}$, and $u,\alpha>0$ make
all compression, insertion and center formulas well defined there.

**Theorem 624.1 (fixed-marginal radius).** For every $0<q<1$,
$0<\eta<1$,

$$
\boxed{\delta_2^{\rm fix}=w_1t/2+v\,d_{\rm mark}(\eta).}
\tag{624.3}
$$

It strictly exceeds $\delta_2$ for $0<\eta<3/5$, and equals
$\delta_2$ for $3/5\le\eta<1$. In the latter interval, for each
fixed $\eta$ there exists ONE CPTP reverse, independent of both
$j$ and $q$, which attains the unrestricted optimum simultaneously
for EVERY $0<q<1$.

Proof. Pinch a feasible $W$ by its $B$-word. This fixes the targets,
contracts their distances and preserves the stipulated marginal,
so each word has its exact target mass. Average further under the
common cyclic unitary on both environments which sends every
target label to the next. The averaged center is invariant, and
within each word its three label distances are equal. Convexity
bounds the resulting total common error by the original maximum.
Consequently the normalized per-word minima add. Word $00$ has
zero radius. Each one-mark word has the radius $t/2$ of $Q_j$:

$$
\nu_\eta=\operatorname{diag}(s/2,s/2,b)
\tag{624.4}
$$

attains it, and the qubit effects
$\frac12\begin{pmatrix}1&\omega^{-j}\\\omega^j&1\end{pmatrix}$
together with scalar effect $1/2$ give the matching converse.
Discarding and preparing the common unmarked $\tau$ does not
change that radius. Word $11$ has exactly (624.2). Choosing invariant
attaining centers independently in the words proves (624.3).

Let $H_{\rm mark}$ denote (620.1) with (624.2). Then

$$
H(c)=w_1tc+vH_{\rm mark}(c),\qquad
H_{\rm mark}'(1/2)=t(2b-t).
\tag{624.5}
$$

When $\eta<3/5$, that derivative is negative, so strict concavity
gives $d_{\rm mark}>H_{\rm mark}(1/2)$. For each $c<1/2$, the
difference between (624.3) and $H(c)$ is positive already through
$w_1t(1/2-c)>0$; at $c=1/2$ its marked contribution is strictly
positive. The difference is continuous on a compact interval and
nowhere zero, so its minimum is positive. This proves the strict
comparison with $\max_cH(c)$. When $\eta\ge3/5$, the marked and
full maxima are all at $c=1/2$, giving equality.

In particular $d_{\rm mark}$ is high for $0<\eta\le\eta_H$,
intermediate for $\eta_H<\eta<3/5$, and low for $3/5\le\eta<1$,
with the same center and value on either boundary.

For an attaining reverse in (624.3), read the retained $B$-word,
keep it, prepare $\tau$ on unmarked factors, (624.4) for a single
mark, and the inserted center from (624.2) for two marks. Pinching
first defines this CPTP map on all inputs. It depends only on
$\eta$, and its output marginal is the pinched input marginal for
every input. For recovered inputs, first discard their environments.

For $3/5\le\eta<1$ its two-mark environmental center has the
particularly explicit expression

$$
\begin{gathered}
\Pi_S=|0\rangle\langle0|+|1\rangle\langle1|,\quad
f=|2\rangle\langle2|,\quad g=bs/2+t^2/4,\\
\Omega_\eta=h\Pi_S\otimes\Pi_S
           +g(\Pi_S\otimes f+f\otimes\Pi_S)+b^2f\otimes f.
\tag{624.6}
\end{gathered}
$$

All coefficients are positive, and $4h+4g+b^2=1$ exactly.
It follows by inserting the low center (624.2): its spin and
singlet parts combine into $hI_{S^{\otimes2}}$, and each one-$S$
sector receives half of $(bs+t^2/2)I_2$. The resulting SINGLE
channel uses $\tau^{\otimes2}$ at $00$, $\tau\otimes\nu_\eta$
at $01$, $\nu_\eta\otimes\tau$ at $10$, and $\Omega_\eta$ at
$11$. Its error, simultaneously for every $q$, is

$$
\max_jd(\rho_j(q)^{\otimes2},\mathcal D_\eta(P_q^{\otimes2}))
=\delta_2(q,\eta)=t\left(q-\frac{s q^2}{2}\right).
\tag{624.7}
$$

This proves the exact quantifier order
$\forall\eta\in[3/5,1)\ \exists\mathcal D_\eta\ \forall q\in(0,1)$,
with one channel common to all labels. $\square$

No impossibility of other simultaneous reverses below $3/5$ is
asserted. At $N=1$ the analogous word-preserving reverse has exact
radius $qt/2$. At $q=0$ all labels coincide; at $q=1$ the
conditional value is (624.2); at $\eta=1$ every radius and gain
vanishes. Joint faithfulness fails at $q=0,1$; at $\eta=1$ with
$0<q<1$ the joint states are faithful but identical. These endpoints
are separate from the open-domain theorem. General-$N$
fixed-positive-$\eta$ radii and an
unknown-$q$ or unknown-intensity critical asymptotic scale remain
outside this append.

## 625. Attribution, independent audit and evidence boundaries

The source of this finite-noise two-copy calculation is
`crossdomain-dec06-round9/decision/proof.txt`, titled
“Faithful rare trine marks at finite noise: the complete two-copy
common reverse radius, centers, and decision witnesses,”
6 December 2026, SHA-256
`755eba877e904c0a80edc2b82b7a90a9409dae56c04d532d8a04a85ed7a0c65d`.
Sections 618–624 preserve its asserted physical
model, full open parameter domain, unrestricted and fixed-marginal
channel quantifiers, centers, witnesses and conclusions. This is
an independent mathematical audit and manuscript edition by a
separate Codex worker in `crossdomain-dec06-round9/decision-review`.
It is serial inspection followed by an independent derivation;
no blind multi-model consensus or additional review dispatch is
represented.

The physical setup, pure-radius antecedent and faithful mixture
are credited to Continuation VII, §§602–611, published in Theory
#551, including the round-8 source attribution and distinct older
recovered-reference problem recorded in §611. The present sections
do not revise or reattribute those results. Sections 612–617 remain
the all-copy pure-mark threshold theorems. Their statement that
finite-positive-noise results are outside THOSE theorems remains
true; the new exact claim here is only at two copies.

The read-only comparison pins are main
`c920f4f2289d2a880b40a23cd9d50e5419afa61e` and Theory
`d7a48df80784cf71d816318ab25a4ad7bf816ed2`. The actual pinned
Continuation VII blob has SHA-256
`0d9dafbb11f4ce3f368199f97abe1484b00449ef41d345eaa2d696e4ca583ada`.
The pinned main module
`D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean`, SHA-256
`e6857c09ffb03c0245c899887e9b5b270d6c61feb930716f7d936352976bb9b9`,
supplies the ordinary-Petz, block trace-norm and entropy interfaces
(`partialTracePetz`, `partialTracePetz_joint`, `traceNorm_joint`,
`refine_entropy_loss`). It does not formally verify the new results.

The proof above is elementary finite-dimensional analysis. Its
literature status is `repo-derived`; no external theorem is needed
for measurement optimality or radius attainment. The source note's
Jenčová–Petz, Eldar–Megretski–Verghese and Eldar–Forney literature
discussion is background, not an uninspected theorem used to justify
the mixed-state formulas here. No worldwide priority, Lean/kernel,
freezing or official acceptance claim is made.

The accompanying native `audit.py` independently forms the physical
Kraus maps and checks exact symbolic polynomial and radical
identities. Its numerical matrix checks are finite floating-point
diagnostics, distinct from the analytic all-parameter proofs above.
They include the literal rank-36 targets, both Kraus completeness
identities, the entire block matrix algebra under compression after
insertion, physical pulled-back effects, all scalar regimes and
boundary sides, total center normalization, actual retained
marginals, all binary pairs, the mixed identification majorants,
and the explicit simultaneous channel. The supplied checker is
also run as a separate subprocess. Real command results, source
digests and numerical residuals belong to `native-terminal.txt`
and `verification.json`; those diagnostics do not prove a universal
statement by sampling.

No repository file or existing manuscript was changed, no build or
worktree was created, and no external post or other worker was
dispatched. Only the assigned audit directory and native runner
artifacts were written. The appendix, audit and useful native
evidence are retained deliverables; no disposable build tree or
download remains.

The native command `/opt/homebrew/bin/python3.12 -B -u audit.py`
exited zero with `ALL_INDEPENDENT_CHECKS_PASSED`. Exact symbolic
checks passed. There were 66 independent matrix cases (43 low,
12 intermediate, 11 high), with maximum absolute residual
$8.882\times10^{-16}$. The separately executed supplied checker
also exited zero on its 111 cases. These numerical counts describe
diagnostics, not the scope of the analytic theorem.

## 追加锚（本行以下为增补区）

## 626. A noncommuting moving environmental corner with extra source coherence

This append returns to the physical ordinary-Petz family of Continuation V,
§372. It is separate from the rare-trine common-reverse-radius experiment in
§§612–625. All logarithms in §§626–633 are natural and all trace norms are
FULL, unhalved trace norms. All spaces are finite dimensional. “Arbitrary
dimension” below means every finite environmental dimension with the same
constants. The read-only comparison pins are main
`514281e6789cd3fdd62b2ba50ec8ce36bafc8cf3` and Theory
`ce9c160be937eb57b6c55a15d1bed1418ff2aa1d`.

The retained system is a qubit, ordered before the environment. For actual
joint densities let

$$
\begin{gathered}
 P=\operatorname{Tr}_E\rho,\qquad Q=\operatorname{Tr}_E\sigma,\\
 Y=\sqrt\sigma(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
 N=\|\rho-Y\|_1.
\tag{626.1}
\end{gathered}
$$

In V §372, $Z$ means the extra SOURCE coherence in $ktsA_t+teZ$.
It is not an environmental reference or a retained likelihood ratio.
Here take $E=\mathbb C^2$ and define

$$
\begin{gathered}
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 A=\operatorname{diag}(a,b),\quad b=1-a,\quad
 0<a\le\tfrac14,\quad 0<p=t^2\le\tfrac14,\quad s=\sqrt{1-p},\\
 0\le k<1,\quad 0<r<1,\quad e=r\sqrt{ab},\quad
 z\in\mathbb R,\quad w=rz/s,\quad |w|<1-k,\quad 0<\tau<1,\\
 B=A+eX,\quad P=\begin{pmatrix}p&kts\\kts&s^2\end{pmatrix},\quad
 Q=\operatorname{diag}(1-\tau,\tau),\\
 \rho=\begin{pmatrix}pA&ktsA+tezX\\ktsA+tezX&s^2A\end{pmatrix},\qquad
 \sigma=\operatorname{diag}((1-\tau)B,\tau A).
\tag{626.2}
\end{gathered}
$$

Thus $C=U=V=W=0$, $D=X$, and $Z=zX$ in the physical block formulas
of V §372. The positive scalar $\tau$ is now arbitrary, and $k=0$ is
also allowed. These are explicit extensions of that definition's prescribed
$\tau=(te)^{12}$ and $0<k<1$. The ratio $r=e/\sqrt{ab}$ here is different
from the ratio $e/a$ in the commuting flag family of VII §§558–601.

**Theorem 626.1 (uniform noncommuting moving-corner collapse).** The two
states in (626.2) are faithful densities with exactly the retained marginals
$P,Q$. Set

$$
 L_p=\log(1/p),\qquad L_a=\frac{\log b-\log a}{b-a}.
$$

For every parameter in (626.2),

$$
\begin{gathered}
 \Delta\ge pe^2\left(\frac{z^2L_p}{4}+\frac{L_a}{2}\right)>0,
 \qquad N\le4te(|z|+1),\\
 \frac{N^2}{\Delta}\le\frac{64}{L_p}+\frac{32}{L_a},
 \qquad \frac{N^2}{\Delta}<6.
\tag{626.3}
\end{gathered}
$$

In particular the score tends to zero uniformly as $a,p\to0$ over ALL
remaining admissible parameters. No positive floor is imposed on $1-r$,
$1-k$, $1-k-|w|$, $|z|$, $\tau$ or $1-\tau$. The scalar $z$ may even be
unbounded as $r\to0$. The uniform assertion is equivalently that the
supremum of scores with $0<a,p\le\varepsilon$ and all the other allowed
parameters tends to zero as $\varepsilon\downarrow0$.

This is a noncommuting $W=0$ family. It makes no assertion about the harder
noncommuting $W=kD$ family, which has reference coherence.

## 627. Exact positivity and both physical marginals

The determinants

$$
 \det B=ab(1-r^2)>0,\qquad \det P=(1-k^2)ps^2>0
\tag{627.1}
$$

prove positivity of $B,P$. Let $G=\operatorname{diag}(t,s)\otimes\sqrt A$.
Then

$$
 \rho=GHG,\qquad \rho_0=P\otimes A=GH_0G,\qquad
 H=\begin{pmatrix}I&kI+wX\\kI+wX&I\end{pmatrix},\quad
 H_0=\begin{pmatrix}I&kI\\kI&I\end{pmatrix}.
\tag{627.2}
$$

The eigenvalues of $H$ are $1+uk+uvw$, $u,v\in\{1,-1\}$.
Consequently $\rho>0$ precisely when $|w|<1-k$. Directly, its Schur
complement at $s^2A$, divided by $p$, equals

$$
 (1-k^2)A-\frac{2kez}{s}X-\frac{e^2z^2}{s^2}XA^{-1}X
 =\sqrt A\bigl[(1-k^2-w^2)I-2kwX\bigr]\sqrt A.
\tag{627.3}
$$

The middle factor has eigenvalues $1-(k+w)^2$ and $1-(k-w)^2$.
This verifies the true source edge without replacing it by an asymptotic
positivity condition. Positivity of $B,A$ and $0<\tau<1$ proves
$\sigma>0$.

Since $\operatorname{Tr}A=\operatorname{Tr}B=1$ and
$\operatorname{Tr}X=0$, both states have trace one and

$$
\begin{gathered}
 \operatorname{Tr}_E\rho=P,\qquad \operatorname{Tr}_E\sigma=Q,\\
 \rho_E=\operatorname{Tr}_R\rho=A,\qquad
 \sigma_E=\operatorname{Tr}_R\sigma=A+(1-\tau)eX.
\tag{627.4}
\end{gathered}
$$

In particular $[A,B]=e[A,X]\ne0$ and
$[\rho_E,\sigma_E]=(1-\tau)e[A,X]\ne0$. Thus the two conditional reference
blocks have no common diagonalizing unitary. For $z\ne0$ also $[A,Z]\ne0$.
When $k>0$ and $\tau\ne1/2$, the actual retained marginals do not commute.
This is not a rotation of a commuting environmental flag construction.

## 628. The actual return and exact entropy-log cancellation

At every allowed positive $\tau$ the literal square root is
$\sqrt\sigma=\operatorname{diag}(\sqrt{1-\tau}\sqrt B,
\sqrt\tau\sqrt A)$. Multiplying by the actual middle factor in (626.1)
gives

$$
 Y=\begin{pmatrix}
 pB&kts\sqrt B\sqrt A\\
 kts\sqrt A\sqrt B&s^2A
 \end{pmatrix},\qquad \operatorname{Tr}Y=1.
\tag{628.1}
$$

The order of the noncommuting roots is retained. No singular reference at
$\tau=0$ is substituted for this state.

Put $d=D(\rho\Vert\rho_0)$ and $\delta=pD(A\Vert B)$. The exact identity is

$$
 \Delta=d+\delta.
\tag{628.2}
$$

Indeed, the retained and environmental marginals of $\rho$ imply

$$
 \operatorname{Tr}\rho\log\rho_0
 =\operatorname{Tr}P\log P+\operatorname{Tr}A\log A.
$$

On the other hand,

$$
\begin{aligned}
 \operatorname{Tr}\rho\log\sigma
 &=p\log(1-\tau)+s^2\log\tau
   +p\operatorname{Tr}A\log B+s^2\operatorname{Tr}A\log A,\\
 \operatorname{Tr}P\log Q&=p\log(1-\tau)+s^2\log\tau.
\end{aligned}
$$

Substitution proves (628.2). It cancels both reference scalar logarithms
and the moving $\log A$ baseline before any estimate. Since $A\ne B$,
$\delta>0$, and therefore $\Delta>0$ throughout the domain.

## 629. Moving-base entropy Hessian without a terminal spectral floor

For a positive matrix $T$ and a Hermitian direction $K$, write

$$
 g_T(K)=\operatorname{Tr}K\,D\log_T[K]
 =\int_0^\infty\operatorname{Tr}K(T+xI)^{-1}K(T+xI)^{-1}\,dx.
\tag{629.1}
$$

If $0<T\le cS$, then

$$
 g_T(K)\ge c^{-1}g_S(K).
\tag{629.2}
$$

To justify this also for indefinite $K$, put $R=(T+xI)^{-1}$ and
$R_0=(cS+xI)^{-1}$. Inverse order gives $R\ge R_0\ge0$. Under column
vectorization the integrand is the quadratic form of $R^T\otimes R$.
The difference

$$
 R^T\otimes R-R_0^T\otimes R_0
 =(R^T-R_0^T)\otimes R+R_0^T\otimes(R-R_0)
$$

is positive semidefinite. Integration and $x=cy$ give
$g_{cS}=c^{-1}g_S$, proving (629.2).

For equal-trace positive $S,T$ and $K=T-S$, twice integrating the Hessian
of $\operatorname{Tr}T\log T$ gives both Bregman identities

$$
\begin{aligned}
 D(T\Vert S)&=\int_0^1(1-u)g_{S+uK}(K)\,du,\\
 D(S\Vert T)&=\int_0^1u\,g_{S+uK}(K)\,du.
\end{aligned}
\tag{629.3}
$$

The gradient is $\log T+I$; the linear trace terms vanish because
$\operatorname{Tr}K=0$.

The factors $H,H_0$ in (627.2) commute, and their eigenvalue ratios are
$1+uvw/(1+uk)$. They are positive and at most
$1+|w|/(1-k)<2$. Hence $\rho\le2\rho_0$, and the entire segment from
$\rho_0$ to $\rho$ lies below $2\rho_0$. Equations (629.2)–(629.3) imply

$$
 d\ge\tfrac14g_{\rho_0}(\rho-\rho_0).
\tag{629.4}
$$

This uses no lower comparison uniform in the parameters. The terminal
source Schur gap may vanish at any rate.

## 630. Relative logarithmic costs through simultaneous spectral collisions

Let $\lambda_-<\lambda_+$ be the eigenvalues of $P$ and set

$$
 D_P=\lambda_+-\lambda_-=
 \sqrt{(1-2p)^2+4k^2ps^2}.
$$

A real eigenbasis for $P$ makes the retained $X$ off-diagonal coefficient
have modulus

$$
 c=\frac{1-2p}{D_P}\ge\tfrac12,
\tag{630.1}
$$

because $p\le1/4$ and $D_P\le1$. In that basis the retained low-high block
of $\rho-\rho_0$ is $tez cX$, up to a sign.

For positive $x,y$ put

$$
 \ell(x,y)=\frac{\log x-\log y}{x-y},\quad
 \ell(x,x)=1/x,\qquad
 \ell(x,y)=\int_0^\infty\frac{du}{(x+u)(y+u)}.
$$

It is positive and decreasing separately in both arguments. In an
eigenbasis of $\rho_0$,
$g_{\rho_0}(K)=\sum_{ij}|K_{ij}|^2\ell(\mu_i,\mu_j)$.
Keeping just the two environmental cross entries in the retained
low-high block and their adjoints gives

$$
\begin{aligned}
 g_{\rho_0}(\rho-\rho_0)
 &\ge2pe^2z^2c^2\{
 \ell(\lambda_-a,\lambda_+b)+\ell(\lambda_-b,\lambda_+a)\}\\
 &\ge4pe^2z^2c^2\ell(p,1)
 \ge pe^2z^2 L_p.
\end{aligned}
\tag{630.2}
$$

Here $\lambda_-\le p$, $\lambda_+\le1$ and $a,b\le1$; also
$\ell(p,1)=L_p/(1-p)\ge L_p$. The integral definition treats the possible
collision $\lambda_-b=\lambda_+a$ with the same inequality. No ordering of
$a$ and $p$ is needed. Consequently

$$
 d\ge pe^2z^2L_p/4.
\tag{630.3}
$$

This is relative to $z^2$; it has no additive remainder as $z\to0$.

For the reference cost,
$A^{-1/2}eXA^{-1/2}=rX$ implies $A+ueX\le(1+r)A$ on $0\le u\le1$.
Use the reverse identity in (629.3), (629.2), and $g_A(X)=2L_a$:

$$
 D(A\Vert B)\ge\frac{e^2g_A(X)}{2(1+r)}
 =\frac{e^2L_a}{1+r}\ge\frac{e^2L_a}{2}.
\tag{630.4}
$$

Combining (628.2), (630.3) and (630.4) proves the loss bound in (626.3).
The comparison remains valid as $r\to1$ without a lower bound on $\det B$.

## 631. The trace-norm bound and uniform moving-corner conclusion

Write $d_0=\sqrt{ab}$ and $d_B=\sqrt{ab-e^2}$. The positive qubit root is

$$
 \sqrt B=\frac{B+d_BI}{\sqrt{1+2d_B}}.
\tag{631.1}
$$

For $j=a,b$ the derivative of $(j+x)/\sqrt{1+2x}$ is
$(1+x-j)/(1+2x)^{3/2}\in[0,1]$ on $0\le x\le d_0$. Also
$d_0-d_B=d_0(1-\sqrt{1-r^2})\le d_0r=e$. Thus each diagonal entry of
$\sqrt B-\sqrt A$ has modulus at most $e$, and its off-diagonal entries
are $e/\sqrt{1+2d_B}$, also at most $e$. Therefore

$$
 \alpha=\|\sqrt B-\sqrt A\|_2^2\le4e^2.
\tag{631.2}
$$

Take the two amplitudes

$$
 U_0=\operatorname{diag}(\sqrt A,\sqrt A)(\sqrt P\otimes I),\qquad
 U_1=\operatorname{diag}(\sqrt B,\sqrt A)(\sqrt P\otimes I).
$$

They satisfy $U_0U_0^*=\rho_0$, $U_1U_1^*=Y$,
$\|U_0\|_2=\|U_1\|_2=1$ and $\|U_1-U_0\|_2^2=p\alpha$.
Factoring the difference of their products and using Schatten Holder yields

$$
 \|\rho_0-Y\|_1\le2\sqrt{p\alpha}\le4te.
\tag{631.3}
$$

Exactly $\rho-\rho_0=tezX\otimes X$, so
$\|\rho-\rho_0\|_1=4te|z|$. The triangle inequality gives
$N\le4te(|z|+1)$. Finally

$$
 (|z|+1)^2\le
 (z^2L_p/4+L_a/2)(4/L_p+2/L_a)
$$

by weighted Cauchy–Schwarz. This proves the score bound in (626.3).
Both $L_p$ and $L_a$ tend to infinity as $p,a\to0$, uniformly over all
remaining allowed parameters. The proof uses exact physical identities
and comparisons at the moving base, including arbitrarily vanishing
source and reference Schur gaps.

## 632. A strict coefficient-six exclusion in every finite dimension

The following larger class explains the strict finite-state assertion and
its behavior under environment channels.

**Proposition 632.1 (proportional source diagonals).** Let $A,B$ be densities
with the same environmental support, and work on that support. Let
$0<\tau<1$, $P=\begin{pmatrix}p&h\\\bar h&1-p\end{pmatrix}>0$,
and let $\rho$ be any joint density satisfying

$$
 \operatorname{Tr}_E\rho=P,\qquad
 \rho_{00}=pA,\qquad \rho_{11}=(1-p)A,
 \qquad \sigma=\operatorname{diag}((1-\tau)B,\tau A).
\tag{632.1}
$$

The off-diagonal source block may be arbitrary complex subject to these
conditions and positivity. Put

$$
 d=D(\rho\Vert P\otimes A),\quad\delta=pD(A\Vert B),\quad
 \alpha=\|\sqrt B-\sqrt A\|_2^2,\quad\beta=p\alpha.
$$

Then, with the actual return and loss (626.1),

$$
\begin{gathered}
 Y=\begin{pmatrix}pB&h\sqrt B\sqrt A\\
 \bar h\sqrt A\sqrt B&(1-p)A\end{pmatrix},\qquad \Delta=d+\delta,\\
 N\le\sqrt{2d}+2\sqrt\beta,\\
 \Delta-\frac{N^2}{6}\ge
 \delta-\beta+\frac{(2\sqrt d-\sqrt{2\beta})^2}{6}.
\tag{632.2}
\end{gathered}
$$

Every datum with $\Delta>0$ has $N^2/\Delta<6$. If $A\ne B$, the slack is
at least $p[D(A\Vert B)-\alpha]>0$. If $A=B$, then $N^2\le2\Delta$.
There is no dimension, spectral-floor or $\tau$ coefficient in these bounds.

*Proof.* The reference root calculation and entropy subtraction in §628
apply word for word, since the source environmental marginal is $A$ and
its diagonal blocks are proportional to $A$. The amplitudes in §631 also
apply in every dimension, with $h$ in place of $kts$. Thus
$\|P\otimes A-Y\|_1\le2\sqrt\beta$.
Quantum Pinsker with natural logs and full trace norm gives
$\|\rho-P\otimes A\|_1\le\sqrt{2d}$.
For completeness, measurement of the positive spectral projection of the
difference has probability difference half its trace norm. Relative-entropy
data processing and the binary inequality
$D_{\rm Ber}(u\Vert v)\ge2(u-v)^2$ give the claim. The binary inequality
follows by twice integrating the second derivative
$1/[u(1-u)]\ge4$ about $u=v$; endpoint cases follow by limits.
The triangle inequality now proves the norm bound. The exact identity

$$
 6(d+\delta)-(\sqrt{2d}+2\sqrt\beta)^2
 =(2\sqrt d-\sqrt{2\beta})^2+6(\delta-\beta)
$$

gives the last line of (632.2).

To prove strictness, let $h_0=\operatorname{Tr}\sqrt A\sqrt B$.
In eigenbases of $A,B$, $q_{ij}=a_i|\langle i|j\rangle|^2$ is a
probability distribution and Jensen gives

$$
\begin{aligned}
 D(A\Vert B)
 &=-2\sum_{ij}q_{ij}\log\sqrt{b_j/a_i}\\
 &\ge-2\log\sum_{ij}q_{ij}\sqrt{b_j/a_i}
 =-2\log h_0.
\end{aligned}
$$

HS Cauchy–Schwarz gives $h_0\le1$, with equality precisely when $A=B$.
If $A\ne B$, then $0<h_0<1$, so

$$
 D(A\Vert B)\ge-2\log h_0>2(1-h_0)=\alpha.
\tag{632.3}
$$

Since $p>0$, $\delta>\beta$, proving strictness. If $A=B$, then
$Y=P\otimes A$ and Pinsker gives $N^2\le2\Delta$, strictly below
$6\Delta$ whenever $\Delta>0$. If $\Delta=0$, both nonnegative costs
vanish, giving $N=0$; no score is assigned there. Singular source densities
are allowed: $P\otimes A$ is faithful on the stated common finite support,
and the trace-entropy formulas use the usual supported convention. $\square$

Theorem 626.1's strict assertion follows by applying this proposition.
The proposition also rules out an above-six example with arbitrary complex
extra source coherence whenever its diagonal hypotheses hold. Its proof
alone does not provide the sharper logarithmic corner collapse for arbitrary
complex directions.

## 633. Actual CPTP compression, precise remaining case and evidence boundary

Apply any environment CPTP map $\mathcal C$ to (626.2), with arbitrary finite
output dimension. Write $A'=\mathcal C(A)$, $B'=\mathcal C(B)$ and
$H'=\mathcal C(X)$, and let $\rho',\sigma'$ be the actual channel outputs.
Linearity and trace preservation give, exactly,

$$
\begin{gathered}
 \operatorname{Tr}_{E'}\rho'=P,\qquad
 \operatorname{Tr}_{E'}\sigma'=Q,\\
 \rho'_{00}=pA',\quad \rho'_{11}=s^2A',\quad
 \rho'_{01}=ktsA'+tezH',\quad
 \sigma'=\operatorname{diag}((1-\tau)B',\tau A').
\tag{633.1}
\end{gathered}
$$

Moreover $(1-r)A\le B\le(1+r)A$, hence
$(1-r)A'\le B'\le(1+r)A'$. Thus $A',B'$ have exactly the same support.
On that actual support Proposition 632.1 applies to these very output
objects. In particular the recomputed ordinary return is

$$
 Y'=\begin{pmatrix}pB'&kts\sqrt{B'}\sqrt{A'}\\
 kts\sqrt{A'}\sqrt{B'}&s^2A'\end{pmatrix}.
\tag{633.2}
$$

This is generally different from $(\operatorname{id}_R\otimes\mathcal C)Y$.
The dimension-independent slack (632.2) holds at the output, and every
positive-loss output score is strictly below six. This is an exclusion of
strict excess in the stated class, not a compressor preserving strict excess
for general inputs.

The Pauli parametrization and its logarithmic output collapse need not
survive an arbitrary environment map. Dephasing in the $A$ eigenbasis sends
$B$ to $A$ and $X$ to zero. The actual output pair is then
$P\otimes A,Q\otimes A$, with $\Delta'=N'=0$ even though the input has
$\Delta,N>0$. Resetting the environment to dimension one has the same effect.

Even a positive output loss need not have a collapsing score. To see the
precise distinction, take $z=0$, fixed $0<k=k_0<1$, fixed $0<r<1$,
$a=p\downarrow0$, and the fixed depolarizing channel
$\mathcal C(T)=T/2+\operatorname{Tr}(T)I_2/4$. Put $\epsilon=e/2$.
Then $A'\to\operatorname{diag}(1/4,3/4)$,
$B'=A'+\epsilon X$ and $\rho'=P\otimes A'$, so $d'=0$.
At this faithful environmental limit the root derivative $L$ solves
$\sqrt{A'}L+L\sqrt{A'}=X$. Its off-diagonal entries are
$1/(\sqrt{a'}+\sqrt{b'})$, whence $\|L\sqrt{A'}\|_1=1$.
The exact return (633.2) and the entropy Hessian give

$$
 N'\sim2k_0\sqrt p\,\epsilon,\qquad
 \Delta'\sim2(\log3)p\epsilon^2,\qquad
 \frac{N'^2}{\Delta'}\longrightarrow\frac{2k_0^2}{\log3}>0.
\tag{633.3}
$$

The top diagonal residual $-p\epsilon X$ is smaller on this norm scale;
the remaining root error is $O(\sqrt p\,\epsilon^2)$ because the output
base stays faithful. Thus these are ordinary fixed-faithful expansions at
the OUTPUT, not substitutions at a moving singular base. Input scores
collapse by Theorem 626.1, while output scores have the positive limit
(633.3). This does not contradict the strict bound in Proposition 632.1.

There is an exact, limited dimension reduction for common spectators.
Append any common finite faithful density $\omega$ to both inputs and
include it in the environment. The actual benchmark is $Y\otimes\omega$,
the loss is $\Delta$, and the norm is $N$. Tracing out that spectator is
an environment-only CPTP map to the original two-dimensional environment;
appending $\omega$ is an inverse on the source, reference and recomputed
benchmark. This proves no bounded-output compression theorem for arbitrary
strict-excess seeds.

The first nearby unresolved branch already has nonzero reference coherence
$W=kD$ with $D=X$ and $A=\operatorname{diag}(a,1-a)$, under its true moving
Schur positivity. Even $C=U=V=0,W=kX,Z=zX$ makes $\log\sigma$ cease to be
retained-block diagonal and invalidates the derivation of (628.2).
The sharp noncommuting continuation $C=D=X,U=uX,V=vX,W=kX$ is also outside
this proof. Nonproportional source diagonal blocks supply another first
boundary. The unrestricted finite-displacement $C(2)$ question, an actual
strict-above-six seed, a dimension-uniform bounded-output environment
compressor preserving strict excess, and its general vanishing relative
residual budget remain unsettled here.

The source of (626.2)–(632.3) and the compression exclusion is
`crossdomain-dec06-round11/petz/proof.txt`, 6 December 2026, SHA-256
`5db7963f7a2ddc9cee32f155884604c9edfd65c8ece0d5effcf8b8380d38d2d0`.
Its native diagnostic `check.py` has SHA-256
`3583468812ca4576ba75d42b8bc20157878fa6186cdd0c09116923f89ec0e333`.
This append supplies a separate analytic audit and a connected edition in
`crossdomain-dec06-round11/petz-review`; (633.3) is an additional independent
scope check. It preserves the inherited physical convention and credits the
commuting flag results of VII §§558–601 without extending their original
claims by assertion. It does not rely on the trine-radius results of
§§602–625.

At the specified main pin, `BKMFlagRefinementPetz.lean` supplies the actual
ordinary-Petz convention; `ReferencePetzChannel.lean` supplies its supported
completion. The inspected `PetzTangentTraceNorm.lean`,
`PetzFixedMarginalNoise.lean` and `PetzProductSourceOverlap.lean` contain
related tangent, noise-continuity and product-overlap results. No inspected
statement is claimed to formally establish the new correlated finite theorem.
The author's saved Yang, arXiv:2609.33815v2, Theorem IV.5, gives pointwise
bounds with spectral coefficients; averaged universal recovery results
must not be substituted for the ordinary return. No external priority or
exhaustive literature-absence claim is made.

The unchanged supplied checker was independently rerun and exited zero on
its eight 210-digit cases. A separately written native replay exited zero
with `ALL_INDEPENDENT_CHECKS_PASSED`, checking 44 exact symbolic identities
and bounded small-matrix spectral diagnostics at 260 decimal digits. These
include true retained/environment marginals, tau cancellation at both
ends, exact spectral collision, moving source/reference Schur edges,
unbounded coherence, complex higher-dimensional coherence, a genuine
3-to-2 CPTP compression, common singular output support, the root metric
comparison, both trace-norm bounds, dephasing, spectators and (633.3).
The real command results are in `native-terminal.log`, exact source hashes
in `source-manifest.json`, and independent replay details in
`independent-replay.py` and `independent-replay.json`. Finite diagnostic
arithmetic is distinct from the analytic universal proof. No Lean, kernel,
freezing, official acceptance or blind multi-model consensus is claimed.
Only the assigned audit target and required runner artifacts were written;
no Git mutation, worktree, build, external post or other dispatch occurred.

## 追加锚（本行以下为增补区）

## 634. Exact prescribed-loss saturation of the physical exponential bound

This appendix uses the ordinary partial-trace recovery of §626 and the
exponential bound of the original volume §37 and continuation I §38.
For states $A,B$ write $d(A,B)=\|A-B\|_1/2$. The entropy loss always uses
the physical source and reference $\rho,\sigma$, with both retained
marginals $P,Q$. Let $Y=\mathcal R_\sigma(P)$ be the actual ordinary return.

**Theorem 634.1.** For every $\ell>0$ and integer $N\ge1$, there are
faithful two-qubit sources and references with the same environmental
marginal, at exact loss $\Delta=\ell$, for which

$$
\lim_{h\downarrow0}d(\rho_h^{\otimes N},Y_h^{\otimes N})
=\sqrt{1-e^{-N\ell}}.\tag{634.1}
$$

This is the sharp finite-loss upper envelope on the physical product
source class with the spectral-compression hypothesis of §37. The
saturating sequence can have $[P_h,Q_h]\ne0$ at every $h>0$.

Proof. For $0<h<1/2$ use

$$
\begin{gathered}
(q_0,q_1)=\frac{(h^4,1)}{1+h^4},\qquad
(x,y)=\frac{(1,h^2)}{1+h^2},\qquad
Q=\operatorname{diag}(q_0,q_1),\quad \kappa=\operatorname{diag}(x,y),\\
P=\operatorname{diag}(1-h^3,h^3),\quad \rho=P\otimes\kappa,\quad
a=q_0x,\quad b=q_1y,\\
\sigma=Q\otimes\kappa+\eta\sqrt{ab}
       (|00\rangle\langle11|+|11\rangle\langle00|),\qquad 0<\eta<1.
\end{gathered}\tag{634.2}
$$

Both partial traces of the off-diagonal perturbation vanish. Positivity
is strict since the active block $M$ has determinant $ab(1-\eta^2)>0$
and the two inactive diagonal entries are positive. Every spectral
function of $\sigma$ compresses diagonally to each environmental label.
Theorem 37.1 therefore applies with its physical ordinary return.
For a direct check use the product basis $v=|i,j\rangle$, in which
$Q\otimes\kappa$ is diagonal. Write $a_v=q_i\kappa_j$,
$w_v=P_{ii}\kappa_j$, and let $\nu_v$ be the spectral law of $\sigma$
at $v$. Because $P\otimes\kappa$ has only within-environment
coherence and every reference spectral projection compresses
diagonally there, the overlap weights are exactly $w_v\nu_v$, all
nonnegative. The overlap of the unit amplitudes
$\sqrt{Q\otimes\kappa}\sqrt K$ and $\sqrt\sigma\sqrt K$ is
$\sum_v w_v\int\sqrt{\lambda/a_v}\,d\nu_v(\lambda)$. Its logarithmic
moment is $-\Delta/2$ by the product entropy identity. Jensen and the
tensor trace-distance comparison for these purifications give the
upper in (634.1) even for the noncommuting choice of $P$ below.

Let $w_a=(1-h^3)x$, $w_b=h^3y$. The product relative entropy identity
subtracts the exact retained divergence. It gives

$$
\Delta_h(\eta)=w_a[\log a-(\log M)_{aa}]
                +w_b[\log b-(\log M)_{bb}].\tag{634.3}
$$

The resolvent representation of the first bracket has positive
integrand

$$
\frac{\eta^2 ab}{(a+u)((a+u)(b+u)-\eta^2ab)},\qquad u\ge0 .
$$

The other integrand exchanges $a,b$. The loss is strictly increasing
and continuous from zero at $\eta=0$ to infinity at $\eta\uparrow1$.
For the latter limit the vanishing eigenvalue of $M$ has nonzero
spectral weight on both active basis vectors at the fixed $h$. Hence
there is a unique $\eta_h\in(0,1)$ that makes $\Delta_h(\eta_h)=\ell$.

For fixed $\eta\in(0,1)$ the eigenvalues of $M/b$ are $1+O(h^2)$ and
$h^2(1-\eta^2)/(1+O(h^2))$, since $a/b=h^2$. The squared weight of the
high eigenvector on $|00\rangle$ is $O(h^2)$ by its eigenvector equation.
Thus the first logarithm bracket in (634.3) tends to
$-\log(1-\eta^2)$ and the second tends to zero. The errors are uniform
on compact subintervals of $(0,1)$ and $h^2|\log h|\to0$. Monotonicity
then gives $\eta_h\to\sqrt{1-e^{-\ell}}$. The positive square root of
$M$ gives its normalized first column

$$
u_h=\frac{(h+\sqrt{1-\eta_h^2})|00\rangle+\eta_h|11\rangle}
              {\sqrt{1+h^2+2h\sqrt{1-\eta_h^2}}}
\longrightarrow u_\ell=e^{-\ell/2}|00\rangle+\sqrt{1-e^{-\ell}}|11\rangle .
$$

For diagonal $P$ the ordinary return is the mixture of the four
normalized square-root columns of $\sigma$ with weights $p_i\kappa_j$.
Its $|00\rangle$ column has weight $w_a$, as does $|00\rangle$ in the
source. Off the dominant component each state has mass $1-w_a$.
Therefore the source and return converge in trace norm to the pure
states $|00\rangle\langle00|$ and $|u_\ell\rangle\langle u_\ell|$.
The tensor trace bound follows by telescoping, and the trace distance
of the two pure limits proves (634.1).

To obtain noncommuting retained marginals, keep the same diagonal of
$P$ and add a real off-diagonal $k\sqrt{p_0p_1}$ for any moving
$0<k<1$. The source stays faithful and $[P,Q]\ne0$. The difference
$\log(Q\otimes\kappa)-\log\sigma$ has no extra off-diagonal entries
within a fixed environmental label, so (634.3) is unchanged by this
source variation. Positivity and exact loss are preserved. The source
changes by half trace distance at most $h^{3/2}$, and its actual return
changes by at most that much by contractivity for the same ordinary
Petz channel. This gives the same limits including (634.1). ∎

## 635. Closed-form comparison with a shared classical outcome

**Theorem 635.1.** Let a binary target experiment be two pure states
$A,B$ of squared overlap $b$. A coarse classical experiment has mass
one on a common atom under the first label and mass $a$ there under
its second label. All other atoms have only second-label mass. A
channel from the target to the coarse experiment exists exactly when
$b\le a$. In this case the minimum, over common CPTP maps from the
coarse experiment back to the target, of the two worst-case half
trace errors equals

$$
\varepsilon(a,b)=\frac{\sqrt{(1+a)^2-4ab}-(1-a)}{2(1+a)}.
\tag{635.1}
$$

Proof. The effect for the common atom acts as the identity on the
first pure vector. Its expectation in the second vector is at least
$b$. Conversely, the first projector plus $(a-b)/(1-b)$ times its
orthogonal complement implements the common effect when $b<1$.
The other outcomes can be generated with their normalized prescribed
second-label probabilities. For $b=1$ feasibility gives $a=1$.

A recovery can be postprocessed to the span of the two pure target
vectors by a channel fixing both states and resetting its orthogonal
complement. It therefore suffices to prepare a state $X$ on the common
atom and another $Z$ on all other atoms. Every recovery has such an
$X$ and an effective $Z$ obtained by averaging its other outputs.
The two outputs are $X,aX+(1-a)Z$.

In their two-dimensional span let $p,q$ be the unit Bloch vectors of
$A,B$, so $p\cdot q=2b-1$. For $X$ with Bloch vector $x$ the first
error is $|x-p|/2$. The best second error is
$(|q-ax|-(1-a))/2$. The latter expression is nonnegative since
$|x|\le1$. Set $D=|q-ap|=\sqrt{(1+a)^2-4ab}$. A common error
bound $\varepsilon$ implies $D\le 2(1+a)\varepsilon+1-a$ by triangle.

For $0<a<1$, put $w=(D-(1-a))/(1+a)$ and $x=p+w(q-ap)/D$.
The candidate is in the Bloch ball because

$$
wD\le\frac{D^2}{1+a}\le2(1+a-2b),
\qquad
2(1+a-2b)-\frac{D^2}{1+a}=\frac{(1+a)^2-4b}{1+a}\ge0.
$$

Here $b\le a$ gives the last inequality and the criterion for the ball
uses $p\cdot(q-ap)=2b-1-a$. Also $D-aw=1-a+w>0$. Choose $Z$ to
have the unit Bloch vector $(q-ax)/|q-ax|$. Both errors are then $w/2$.
For $a=0$ the input distinguishes the labels exactly. For $a=1$ both
outputs coincide and the midpoint attains the half trace radius
$\sqrt{1-b}/2$. These agree with (635.1). ∎

## 636. Exact decision limits of the same ordinary Petz pair

**Corollary 636.1.** In the physical pair of Theorem 634.1, write
$a=e^{-N\ell}$. In the limiting joint and retained experiments for
source versus ordinary return, the equal-prior success probabilities
respectively are

$$
\frac{1+\sqrt{1-a}}2,\qquad 1-\frac a2 .\tag{636.1}
$$

The retained-to-joint reverse deficiency converges to

$$
\varepsilon(a,a)=\frac{\sqrt{(1-a)(1+3a)}-(1-a)}{2(1+a)} .\tag{636.2}
$$

The same statements, with $a=e^{-\lambda}$, hold along faithful
physical families at exact losses $\ell_N>0$ with $N\ell_N\to\lambda$
for any $\lambda\in[0,\infty]$. The peak reverse deficiency is
$(\sqrt2-1)/2$ at $a=(2\sqrt2-1)^{-1}$.

Proof. The pure limits have squared joint overlap $a$. Their actual
retained partial traces are diagonal and share only $0^N$, with
probabilities one and $a$. Helstrom's formula gives (636.1) and
Theorem 635.1 gives (636.2) by taking $b=a$. The maximum follows by
setting $z=(1-a)/(1+a)$ and maximizing $(\sqrt{2z-z^2}-z)/2$.

Equal-prior success is continuous in the half trace distances of the
labels. Reverse deficiency is also continuous, since triangle and
contractivity bound its change by the sum of the largest change in a
coarse label and the largest change in a target label, with the same
channels available for both experiments. For fixed $N,\ell$ this gives
the physical limit directly. For moving $N,\ell_N$, choose $h_N>0$
so that the single-copy physical source and return at exact loss
$\ell_N$ are each within $N^{-2}$ of their respective pure limits.
Pointwise convergence at every fixed $\ell_N$ permits this choice.
Tensor telescoping and retained partial trace contractivity give
convergence of the decisions and deficiency. The forward channel is
the actual partial trace throughout. The actual reference and retained source determine the ordinary return.
The decision experiment uses the source and that return as its two labels. ∎

## 637. Provenance and scope of the prescribed-loss family

The bounds cited in §634 follow from §37's physical product-source
comparison and continuation I Theorem 38.1. Proposition 41.1 gives
infinitesimal coefficient-four attainment in the same active-block
architecture. Theorems 634.1 and 635.1 give the prescribed-loss family
and its exact common-channel comparison. The comparison uses the
half trace normalization of A. Jenčová, *Comparison of quantum binary
experiments*, arXiv:1110.4792v2, §§3.1–3.2, Theorems 2 and 4. The
original version was checked for its deficiency criteria and abelian
sufficiency scope. The isolated Pro audit `c51098ab-6063-474e-9436-14f171bc7b03` returned
observed `gpt_6_pro`, effort `pro` and terminal `stop`. It verified
fixed positive loss tuning, convergence and the shared-atom minimax
for $b=a$. Its spectral-weight objection uses the eigenbasis of the
noncommuting source. The directly checked premise of Theorem 37.1
uses the product basis of the diagonal $Q\otimes\kappa$. The positive
weights in that basis are given explicitly in §634. Contractivity
also proves the noncommuting saturation limits on its own. The owner
checked the extension to $b\le a$ and its endpoint cases. The general ordinary coefficient-six problem and
the full reference-coherent family of §633 remain open.

## 追加锚（本行以下为增补区）

## 638. A sharp coefficient for moving noncommuting reference coherence

Use the physical partial trace of §626 with $A=\operatorname{diag}(a,1-a)$,
$0<a,p\le1/4$, $t=\sqrt p$, $s=\sqrt{1-p}$, and the real Pauli matrix
$X$ exchanging the two environmental coordinates. Set

$$
e=r\sqrt{a(1-a)},\quad 0<r<1,\quad g=1-r\ge2p,\quad
0<k<1,\quad k+|rz/s|<1,\quad
B=A+eX,\quad C=tekX,\quad \tau=(te)^{12}.
$$

Keep the actual joint source and retained states of (626.2), including its
source coherence $tezX$. Put $b_h=\sqrt{\tau/(1-\tau)}$ and use the true
reference

$$
\sigma=(1-\tau)S,qquad
S=\begin{pmatrix}B&b_h C\\b_h C^*&b_h^2 A\end{pmatrix}.
\tag{638.1}
$$

Thus $W=kX$ in the physical reference of V §372 and both retained
marginals are unchanged from (626.2). Its lower Schur matrix is
$F=A-C^*B^{-1}C$. Because $B\ge gA$ and
$XA^{-1}X=A/[a(1-a)]$,

$$0\le C^*B^{-1}C\le pk^2r^2 A/g\le A/2.$$

Both joint states are faithful, with their stated actual marginals.
Write $Y$ for the ordinary return, $N=\|\rho-Y\|_1$, and $\Delta$ for
its physical entropy loss. Subscript $d$ on $Y,N,\Delta$ denotes the
same computations using the reference with the two diagonal blocks
of (638.1) and zero cross block.

**Theorem 638.1.** As $a,p\downarrow0$ the limsup of $N^2/\Delta$ over
all the displayed admissible $r,k,z$ is at most $4$. The loss is
strictly positive for all sufficiently small $a,p$ in this class.
This gives an eventual strict coefficient-six exclusion, including
moving $r\uparrow1$ with $1-r\ge2p$ and both moving source Schur edges.
The uniform limiting coefficient $4$ is attained by a physical
sequence in Theorem 640.1.

## 639. Loss and return estimates on the same physical reference

By (626.3), $N_d=o(1)\sqrt{\Delta_d}$ uniformly, and

$$\Delta_d\ge pe^2\left(\frac{z^2\log(1/p)}4+\frac{L_a}2\right),
\qquad L_a=\frac{\log((1-a)/a)}{1-2a}.$$

Isometric compression and operator concavity of the logarithm give
$(\log S)_{00}\le\log B$ and $(\log S)_{11}\le\log(b_h^2 A)$.
Define the nonnegative lower-block cost

$$H=s^2\operatorname{Tr}A[\log(b_h^2 A)-(\log S)_{11}].$$

The diagonal part of $\Delta-\Delta_d$ contributes at least $H$.
The lower Schur block of $S+uI$ is

$$D_u=b_h^2[A-C^*(B+u)^{-1}C]+uI\ge (b_h^2A+uI)/2.$$

The cross block of the inverse is $-(B+u)^{-1}b_h C D_u^{-1}$.
The log resolvent integral and $B\ge ga I$ therefore give

$$\|(\log S)_{01}\|
\le C_0 b_hte\frac{\log(g/b_h^2)}{a(g-b_h^2)}
\le C_1\frac{b_hte}{ga}(1+|\log b_h|),$$

where $b_h^2\le g/2$ for sufficiently small $p$ by the original
schedule. Positivity of the source gives $e|z|\le s\sqrt{a(1-a)}$
and $\|\rho_{01}\|_1\le3t$. Thus the cross loss error divided by
$pe^2$ is bounded by a constant times

$$\frac{b_h}{gae}(1+|\log b_h|)
\le C_2 t^4e^3(1+|\log(te)|)=o(1).$$

Here $g\ge2p$, $e^2\le a$ and $b_h\asymp(te)^6$. This proves
$\Delta\ge H+(1-o(1))\Delta_d$ uniformly.

For the return set $K_Q=\sqrt S\operatorname{diag}(I,b_h^{-1}I)$
and $K_d=\operatorname{diag}(\sqrt B,\sqrt A)$. Their products with
$\sqrt{P\otimes I}$ are unit Hilbert–Schmidt amplitudes for $Y,Y_d$.
Let $E_0,E_1$ be the two column differences in $K_Q-K_d$. The positive
root Hölder inequality gives $\|E_0\|_{\mathrm{HS}}=O(\sqrt{b_hte})$.
Consequently $\sqrt p\|E_0\|_{\mathrm{HS}}=o(1)\sqrt{\Delta_d}$
uniformly because $b_h t/e=O(t^7 e^5)$.

For the lower column let $J$ embed the environment into the bottom
retained block. The two terms of $E_1=\sqrt S J/b_h-J\sqrt A$
have Hilbert–Schmidt norm one. In the eigenbases $Au_i=a_i u_i$
and $Sv_j=\lambda_jv_j$, their overlap is the mean of
$\sqrt{\lambda_j/(b_h^2a_i)}$ with probabilities
$a_i|\langle Ju_i,v_j\rangle|^2$. The logarithmic mean equals
$-H/(2s^2)$ by definition of $H$. Scalar Jensen gives
$s^2\|E_1\|_{\mathrm{HS}}^2\le H$.

Multiplying $E_i$ by the $i$th row block of $\sqrt{P\otimes I}$
multiplies its Hilbert–Schmidt norm by $\sqrt{P_{ii}}$, since that
row times its adjoint equals $P_{ii} I$. The trace-norm distance
between the two row states is at most twice the amplitude distance.
Consequently

$$N\le N_d+2\sqrt p\|E_0\|_{\mathrm{HS}}+2s\|E_1\|_{\mathrm{HS}}
\le o(1)\sqrt{\Delta_d}+2\sqrt H.$$

Scalar Cauchy–Schwarz and the lower loss bound prove Theorem 638.1.

## 640. A physical sequence attaining four

**Theorem 640.1.** With fixed $0<r,k<1$, set $a=p=t^2$ and $z=0$.
Let $d_*=k^2r^2/(1-r^2)$. For the actual states of §638,

$$\Delta/p\longrightarrow d_*,\qquad N/t\longrightarrow 2\sqrt{d_*}.$$

Proof. Write $D=C^*B^{-1}C$. Direct inversion gives

$$D=pd_*\begin{pmatrix}a&-e\\-e&1-a\end{pmatrix},
\qquad \operatorname{Tr}D=pd_*.$$

The source is $P\otimes A$ and $\Delta_d=pD(A\Vert B)=o(p)$.
The smaller eigenvalue of $B$ is comparable to $a$, and its squared
weight in the second environmental coordinate is $O(a)$, as follows
from the eigenvector equation. Its mass in $A$ is $O(a)$, and the
larger eigenvalue tends to one. This proves the entropy claim.

For the lower log compare $D_u$ with $D_u^0=b_h^2F+uI$. The order
$0\le B^{-1}-(B+u)^{-1}\le\min(1,u/(ga))B^{-1}$ bounds the norm of
$D_u-D_u^0$ by $O(b_h^2p\min(1,u/a))$ on the fixed $r$ path.
Both are bounded below by $(b_h^2a+u)/2$. The inverse identity and
integration at $u=a$ give

$$\|(\log S)_{11}-\log(b_h^2F)\|
=O\bigl(b_h^2p(1+|\log b_h|)/a\bigr)=o(p).$$

The top inverse correction is
$(B+u)^{-1}b_h C D_u^{-1}b_h C^*(B+u)^{-1}$, whose integral costs
$O(b_h^2pe^2(1+|\log b_h|)/a^2)=o(1)$. It is multiplied by $pA$ in
the loss. The cross contribution is $o(p)$ by §639. Therefore
$\Delta=s^2\operatorname{Tr}A(\log A-\log F)+o(p)$.
Along $M=A-\theta D$ the derivative paired with $M$ is
$\operatorname{Tr}M\,D\log_M[D]=\operatorname{Tr}D$. Since
$D\le\zeta A$ with $\zeta=O(p)$, positivity of the log derivative gives
$D\log_M[D]\le \zeta I/(1-\zeta)$. Pairing with
$A=M+\theta D$ and integrating over $[0,1]$ proves that the trace
is $\operatorname{Tr}D(1+O(p))$. This gives the loss limit.

For the actual square root write
$\sqrt S=\begin{pmatrix}L&S_{01}\\ S_{01}^*&V\end{pmatrix}$ and
$U=S_{01}/b_h$. Squaring gives $\|V\|\le b_h$ and $LU+UV=C$.
Hölder continuity gives $\|L-\sqrt B\|=O(\sqrt{b_hte})$ and hence
$L\ge c\sqrt a I$ on the attaining path. The Sylvester integral
then gives $\|U\|=O(te/\sqrt a)=O(t)$. The same equation gives

$$\|U-B^{-1/2}C\|
=O\bigl(\sqrt{b_hte}\,te/a+b_h t/\sqrt a\bigr)=o(t^3),$$

since $b_h\asymp t^{12}$. Now
$(V/b_h)^2=A-U^*U=F+o(t^4)$ and $V/b_h=\sqrt F+o(t^2)$.
Thus $K_Q$ differs by $o(t^2)$ in norm from the triangular amplitude
with blocks $\sqrt B$, $B^{-1/2}C$, $0$, $\sqrt F$, in that order.
The corresponding row states differ by $o(t^2)$.

The small eigenvalue of $B$ is $a(1-r^2)(1+o(1))$, with projector
tending to $|0\rangle\langle0|$. It follows that
$B^{-1/2}C/t\to\sqrt{d_*}|0\rangle\langle1|$ and
$\sqrt F\to|1\rangle\langle1|$. The diagonal changes of the triangular
return from $Y_d$ are $O(t^2)$, since $F-A=-D$ and its upper cross
amplitude has norm $O(t)$. The leading upper-right change is
$s^2B^{-1/2}C\sqrt F$. The other cross contribution is
$kts\sqrt B(\sqrt F-\sqrt A)=O(t^2)$ by the root Hölder estimate.
Also $N_d=O(te)=O(t^2)$. The resulting Hermitian off-diagonal limit
has full trace norm $2\sqrt{d_*}$, proving the return limit. ∎

## 641. Sources and verification

The diagonal-reference comparison is the physical moving result of
Theorem 626.1. The present proof uses V §372's original positive
schedule, the actual square-root columns and the resolvent of the
reference containing $W=kX$.
The completed GPT Pro audit `f014986a-624d-4ce6-953a-3357cc4ab756` checked the matrix argument conditional on its inherited inputs, and direct source verification of Definition 372.1 and Theorem 626.1 confirmed the physical formulas, actual marginals and quoted uniform bounds.
The native check evaluates the full
$4\times4$ matrices and the conditional amplitude inequality at
700 decimal digits for separated, moving-edge and attaining paths.
The analytic arguments give the uniform quantifiers. The window
$1-r<2p$ and the unrestricted ordinary coefficient-six problem
remain open.

## 追加锚（本行以下为增补区）

## 642. The sharp limit over the full faithful reference-coherence family

Keep the original physical matrices and the schedule of (638.1). Write
$b_h=\sqrt{\tau/(1-\tau)}$, $g=1-r$, and $S=\sigma/(1-\tau)$.
In this section, replace $g\ge 2p$ by the exact reference positivity
condition
$$
g>pk^2r^2.
$$

Indeed, conjugating $S$ by $\operatorname{diag}(A^{-1/2},A^{-1/2})$
gives diagonal blocks $I+rX,b_h^2I$ and cross block $b_h t r kX$.
On the two eigenspaces of $X$ the relative lower Schur eigenvalues are
$1-pk^2r^2/(1+r)$ and $1-pk^2r^2/g$. The source still has the exact
condition $k+|rz/s|<1$, and the retained marginals are still the physical
$P,Q$ of (626.2). All loss and distance conventions are those of §638.

**Theorem 642.1 (Sharp uniform four on the faithful family).** Over
the physical two-qubit family of §638 with the exact positivity
conditions above, the uniform limiting supremum of $N^2/\Delta$ as
$a,p\downarrow0$ is $4$. The physical loss is positive throughout the
family for sufficiently small $a,p$. Both source and reference
relative Schur eigenvalues may tend to zero at arbitrary rates.

The proof uses the spectral data of the actual reference logarithm and
the actual square-root columns. The relevant transition compares $k$
to $b_h$. The following two estimates cover this transition.

## 643. Loss and return when the coherence is comparable to the reference weight

**Lemma 643.1.** For each fixed finite $M$, over faithful members with
$k\le M b_h$, the score tends uniformly to zero as $a,p\downarrow0$.

The block Young inequality gives
$$
S\le\operatorname{diag}
\left(B+\epsilon^{-1}CA^{-1}C^*,\ b_h^2(1+\epsilon)A\right)
\qquad(\epsilon>0).
$$

Here $CA^{-1}C^*=pk^2r^2 A$. Take $\epsilon=pkr$,
$\theta=kr$, and $B'=A+eX/(1+\theta)$. The upper block is
$(1+\theta)B'$. Operator monotonicity of log and exact cancellation of
the retained terms as in (628.2) give
$$
\Delta\ge D(\rho\Vert P\otimes A)+pD(A\Vert B')
          -p\log(1+\theta)-s^2\log(1+\epsilon).
$$

Equations (629.4) and (630.2) bound the first term by
$pe^2 z^2 L_p/4$ from below. Equation (626.3) at $z=0$ bounds the second
by $pe^2L_a/[2(1+\theta)^2]$ from below. Here $L_p=\log(1/p)$ and
$L_a=\log((1-a)/a)/(1-2a)$. The two negative terms cost at most
$2pkr$, and $kr/e^2\le M b_h/e^2=O_M(t^6e^4)$. Hence
$\Delta\ge cpe^2(z^2L_p+L_a)$ eventually, for an absolute $c>0$.

Put $S_d=\operatorname{diag}(B,b_h^2 A)$ and let $J_1$ be the
lower-block inclusion. The lower column difference
$E_1=(\sqrt S-\sqrt{S_d})J_1/b_h$ satisfies the exact Sylvester equation
$$
\sqrt S\,E_1+E_1 b_h\sqrt A=\binom{C}{0}.
$$

Let $A u_j=a_j u_j$ for $j=0,1$, with $a_0=a$. Thus
$E_1u_j=(\sqrt S+b_h\sqrt{a_j}I)^{-1}(Cu_j,0)^T$. For $j=1$ the
inverse bound immediately gives $O(te k/b_h)$. For $j=0$ the vector
$Cu_0$ is proportional to $u_1$. Let $v_h,v_l$ be the two unit
eigenvectors of $B$, with eigenvalues $x_h,x_l$ in decreasing order.
Since $x_l\le a$ and $x_h\ge1-a$, the eigenvector equation gives
$|\langle v_l,u_1\rangle|\le 2e$. The resulting low component in the
inverse is bounded by $2e/(b_h\sqrt a)\le2/b_h$ before multiplying by
$te k$. For the high component, the spectral projection $\Pi$ of $S$
onto eigenvalues at most $1/2$ satisfies
$$
\|\Pi(v_h,0)^T\|\le4\|(S-x_h I)(v_h,0)^T\|\le4b_hte k.
$$

The indicated inverse applied to $(v_h,0)^T$ therefore has norm at
most $\sqrt2+4te k/\sqrt a$. This proves
$\|E_1\|_{\rm HS}=O(te k/b_h)=O_M(te)$ through arbitrary reference
Schur collapse. Hölder continuity on the upper root column gives
$p\|E_0\|_{\rm HS}^2\le C p b_hte k=o(pe^2)$. The unit amplitude
comparison in §639 gives $N\le C_Mte(1+|z|)$. Combining the estimates
proves the lemma.

## 644. The two spectral contributions to the cross logarithm

**Lemma 644.1.** Along every faithful sequence with $r\ge1/2$ and
$L=k/b_h\to\infty$, as $a,p\downarrow0$,
$$
\Delta\ge(1-o(1))H+(1-o(1))\Delta_d ,
$$
where $H$ and $\Delta_d$ are as in §639. The errors are uniform in
the two Schur gaps.

Write $J=b_hC$, $D_0(u)=b_h^2 A+uI$,
$K_u=J^*(B+uI)^{-1}J$, $D(u)=D_0(u)-K_u$,
$T_u=(B+uI)^{-1}J$ and $R_u=D(u)^{-1}-D_0(u)^{-1}$. Then
$H=s^2\int_0^\infty\operatorname{Tr}(A R_u)\,du$. The upper
diagonal inverse correction is positive and the cross inverse is
$-T_uD(u)^{-1}$. The physical loss is consequently bounded below by
$\Delta_d+H$ minus the integral of
$2|\operatorname{Tr}(\rho_{10}T_uD(u)^{-1})|$.

Split the cross inverse into $T_uR_u+T_uD_0(u)^{-1}$. The norm bounds
$$
\|A^{-1/2}\rho_{10}A^{-1/2}\|\le ts,\qquad
A^{1/2}(B+uI)^{-1}A^{1/2}\le I/g,qquad
A^{-1/2} J A^{-1/2}=b_h t r k X
$$
give
$$
2|\operatorname{Tr}(\rho_{10}T_uR_u)|
\le\frac{2p b_h r k}{s g}\,s^2\operatorname{Tr}(A R_u).
$$

Reference positivity and $r\ge1/2$ bound the prefactor by $C/L$.

For the second term expand in $v_i$ for $B$ and $u_j$ for $A$.
Put $y_j=b_h^2 a_j$ and write $J_{ij}=\langle v_i,J u_j\rangle$,
$\rho_{ji}=\langle u_j,\rho_{10}v_i\rangle$. Let
$$
I_\nu(x,y)=\int_0^\infty\frac{du}{(x+u)(y+u)^\nu}
\qquad(\nu=1,2).
$$

The linear cross integral is bounded by
$2\sum_{i,j}|\rho_{ji}J_{ij}|I_1(x_i,y_j)$. Since
$R_u\ge D_0(u)^{-1}K_u D_0(u)^{-1}$ by the positive inverse
expansion, independently
$$
H\ge s^2\sum_{i,j} a_j |J_{ij}|^2 I_2(x_i,y_j).
$$

The high top eigenvalue $x_h\ge3/4$. Its two cross terms cost
$O(b_h pe k(1+|\log b_h|+|\log a|))=o(pe^2)$, by the logarithmic
divided difference, $\|\rho_{10}\|_1\le3t$, and $e\asymp\sqrt a$
on this domain. For the low top eigenvector its coordinate moduli are
comparable to $1,e$ by the eigenvector equation. Also $|z|\le2$.
Thus for $j=0,1$,
$$
\frac{2|\rho_{jl}|y_j}{s^2 a_j|J_{lj}|}\le C/L,
\qquad \frac{2|\rho_{jl}J_{lj}|}{y_j}\le CpaL.
$$

These follow from $|J_{l0}|\asymp b_htak$,
$|J_{l1}|\asymp b_ht\sqrt a k$, $|\rho_{0l}|\le Cta$ and
$|\rho_{1l}|\le Ct\sqrt a$.

Write $q=x/y$, $I_1=y^{-1}A_1(q)$, $I_2=y^{-2}A_2(q)$.
Here $A_1(q)=\log(q)/(q-1)$ with its continuous value at one, and
$A_2(q)=\int_0^\infty [(q+v)(1+v)^2]^{-1}dv$. For $q\le1$ the
$[0,1]$ part of $A_1$ is at most $2 A_2$, its tail is at most
one, and $A_2\ge\log(2)/4$. For $q\ge1$ the bound
$A_2\ge1/[4(q+1)]$ gives $A_1/A_2\le C(1+\log q)$.

For each low pair with $q\le\exp(\sqrt L)$, its cross term is at
most $C(1+\sqrt L)/L$ times its nonnegative lower contribution to
$H$. When $q>\exp(\sqrt L)$, use
$A_1(q)\le2\sqrt L\exp(-\sqrt L)$ for large $L$. The absolute
cost is then at most $Cpa L^{3/2}\exp(-\sqrt L)=o(pe^2)$.
Together the estimates bound the cross integral by
$o(H)+o(pe^2)$. The lower bound in (626.3) proves the lemma.

## 645. Uniform conclusion and attained sharpness

Put $K=\sqrt S\operatorname{diag}(I,b_h^{-1}I)$ and
$K_d=\operatorname{diag}(\sqrt B,\sqrt A)$. Since
$K^*K=\begin{pmatrix} B&C\\ C^*&A\end{pmatrix}$,
$\operatorname{Tr}[(P\otimes I)K^*K]=1$ by
$\operatorname{Tr}A=\operatorname{Tr}B=1$ and $\operatorname{Tr}C=0$.
The same holds for $K_d$. The two matrices
$K\sqrt{P\otimes I}$ and $K_d\sqrt{P\otimes I}$ are unit
Hilbert–Schmidt amplitudes with row states $Y,Y_d$.
The column differences $E_0,E_1$ of $K-K_d$ are multiplied
with Hilbert–Schmidt factors $\sqrt p,s$ by the two row blocks of
$\sqrt{P\otimes I}$. The full trace-norm distance of the row states is
at most twice their amplitude distance. Thus
$$
N\le N_d+2\sqrt p\,\|E_0\|_{\rm HS}+2s\,\|E_1\|_{\rm HS}
\le2\sqrt H+o(\sqrt{\Delta_d}).
$$

The last inequality uses (626.3), the upper-column root bound
$p\|E_0\|_{\rm HS}^2/\Delta_d\le Cb_h t/e$ and the actual
lower-column spectral Jensen bound $s^2\|E_1\|_{\rm HS}^2\le H$
from §639. The former uses only the norm of the cross block. The
latter uses the two unit Hilbert–Schmidt columns and the lower diagonal
of $S$. Both are uniform in the relative reference Schur gap.
Weighted Cauchy–Schwarz and Lemma 644.1 give the upper bound $4$ in
the limit when $r\ge1/2$ and $k/b_h\to\infty$.

Every sequence has a subsequence with $r\le1/2$, with $k/b_h$ bounded,
or with $r\ge1/2$ and $k/b_h\to\infty$. Applying this to any sequence
of putative violations proves the uniform bound. The same selection
proves eventual strict positivity of the loss from the positive
bounds in Theorem 638.1 and Lemmas 643.1 and 644.1. The actual sequence
of Theorem 640.1 attains $4$. This proves Theorem 642.1.

The finite native replay checks the actual four-dimensional matrices
at 700 decimal digits, including coherent corners with positive
relative Schur eigenvalues as small as $10^{-65}$, with $k/b_h$
running from $1$ to $10^{45}$. The analytic estimates establish the
uniform conclusion. The unrestricted ordinary-Petz coefficient-six
question remains open.

## 646. A lower-logarithm obstruction in the same physical family

**Proposition 646.1.** There are faithful paths in Theorem 642.1 along
which $\Delta/H\to0$ and $N^2/\Delta\to0$.

Fix small $a,p$ first and put $k=b_h(r)/(rs)$ and
$w=rz/s=1-2k$. The function $1-r-p b_h(r)^2/s^2$ decreases strictly
and has one root $r_*$ in $(0,1)$. With $r$ just below that root both
states are faithful. At the root the reference has a simple zero
eigenvalue with normalized physical eigenvector
$$
v=\frac{(s A^{-1/2}u_-,t A^{-1/2}u_-)^T}{\sqrt M},
\qquad Xu_-=-u_-,\qquad M=\langle u_-,A^{-1}u_-\rangle ,
$$
where $\|u_-\|=1$. This follows from the negative-$X$ block after
the congruence of §642. The whitened source cross entry on that channel
is $ts(k-w)=ts(3k-1)$. Consequently the physical source mass on $v$
is $6k_*ps^2/M$, while the weighted lower-block mass of $v$ for $H$
is $ps^2/M$. The other reference eigenvalues stay positive at fixed
$a,p$. Dividing both logarithmic expressions by
$-\log\lambda_{\min}(S)$ gives $\Delta/H\to6k_*$ as
$r\uparrow r_*$. For $a=p\downarrow0$, one has $r_*\to1$ and
$k_*\to0$. Choose $r<r_*$ in each row sufficiently close to realize
the ratio limit along the diagonal sequence. The resulting
$k/b_h=1/(rs)\to1$, so Lemma 643.1 gives the second limit.

Independent GPT Pro reviewed the two physical spectral channels,
moving-scale comparison and bounded-$k/b_h$ proof. An independent
Codex replay checked the loss and actual return estimates in the
bounded-$k/b_h$ region against the pinned source. The present proof
retains the exact dependent statements (626.3), (628.2),
(629.4)–(630.2), Theorems 638.1 and 640.1, and the unit-amplitude
estimates in §639.

## 追加锚（本行以下为增补区）

## 647. The finite-copy experiment of the physical attaining family

Use exactly the attaining path of Theorem 640.1. Both $r$ and $k$ are
fixed in $(0,1)$, $a=p=t^2$, $z=0$, and the physical source and its
ordinary Petz return are $\rho=P\otimes A$ and $Y$. Set
$$
d=\frac{k^2r^2}{1-r^2},\qquad
\lambda_0=1-k^2,\qquad \lambda_1=1-k^2+d.
$$
Each block acts on the environment, ordered $(|0\rangle,|1\rangle)$.
In (638.1) the flip $X=|0\rangle\langle1|+|1\rangle\langle0|$
acts in that basis. The first tensor factor is retained by the
physical channel $\Phi=\operatorname{Tr}_E$, with
$\Phi(\rho)=P$ and $\Phi(\sigma)=Q$. The physical entropy loss is
$\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. Both inputs are faithful
for sufficiently small positive $p$ by the exact source conditions
in §642. Use half the trace norm for state distance and maximum
per-label state distance for channel simulation error. Deficiency
is the infimum of this error over one common CPTP map.

**theorem 647.1 (Pure and Poisson limits under the actual partial trace).**
For any sequence $t\downarrow0$ and positive integers $N$ with
$Np\to\xi\in[0,\infty)$, the two-label experiment
$(\rho^{\otimes N},Y^{\otimes N})$ admits common CPTP simulations in
both directions with vanishing error to a pair of pure qubit states with
overlap $e^{-d\xi/2}$. Its physical retained experiment
$(P^{\otimes N},\Phi(Y)^{\otimes N})$ likewise admits simulations in
both directions to $\operatorname{Pois}(\xi\lambda_0)$ and
$\operatorname{Pois}(\xi\lambda_1)$. The entropy scale of the original
partial trace satisfies $N\Delta\to d\xi$.

Use the actual triangular amplitude from §640,
$$
K_{\rm tri}=\begin{pmatrix}\sqrt B&L\\0&\sqrt F\end{pmatrix},
\qquad L=B^{-1/2}C,\qquad F=A-C^*B^{-1}C .
$$
Theorem 640.1 and its square-root estimate give $K=K_{\rm tri}+o(p)$
and $L/t\to\sqrt d\, |0\rangle\langle1|$. The trace of the
triangular return is one because its amplitude Gram matrix has
diagonal blocks $B,A$, both of trace one, and cross block $C$ of trace
zero. The triangular replacement costs $o(p)$ in single-copy trace
norm, hence $o(1)$ on the tensor power by telescoping.

The Cholesky factor of $P$ has columns $(t\sqrt{\lambda_0},0)^T$ and
$(kt,s)^T$. Thus the triangular return is
$$
\lambda_0p\operatorname{diag}(B,0)+\Gamma\Gamma^*,
\qquad
\Gamma=\begin{pmatrix}kt\sqrt B+sL\\s\sqrt F\end{pmatrix}.
$$
Write $u_0,u_1$ for the environmental coordinate vectors and
$e_{ij}=|i\rangle\otimes u_j$. By the entries of $F$ in §640, its
eigenvalues are $p+O(p^2)$ and $1-(1+d)p+O(p^2)$. Its eigenvectors
rotate from the coordinate basis by $O(pe)=O(t^3)$, since its
off-diagonal has magnitude $pde$ and its diagonal gap tends to one.
Hence $\sqrt F u_0/t\to u_0$ and $\sqrt F u_1=u_1+O(p)$.
Also $\|\sqrt B u_0\|=t$ and $\sqrt B u_1\to u_1$. It follows that
$$
\Gamma u_0/t\to e_{10},\qquad
\Gamma u_1=e_{11}+t(k e_{01}+\sqrt d\,e_{00})+o(t).
$$
Replace the first rare component by $\lambda_0p\,|e_{01}\rangle
\langle e_{01}|$, the second by $p\,|e_{10}\rangle\langle e_{10}|$.
Each replacement costs $o(p)$ in trace norm. The dominant component
has weight $1-(1+\lambda_0)p+o(p)$ by trace one. The same two rare
components approximate $\rho$, by using $\sqrt A$ for both diagonal
blocks of its amplitude and zero cross block. Its dominant vector
is proportional to $s e_{11}+kt e_{01}$.

Apply the same unitary under both labels that rotates this last vector
to $e_{11}$ in the $e_{11},e_{01}$ plane. Replace the two rare
projectors by their unrotated coordinate projectors. Their total
weighted error remains $o(p)$. The transformed dominant vectors
are within $o(t)$ of $e_{11}$ and
$\psi_t=\cos(\sqrt d\,t)e_{11}+\sin(\sqrt d\,t)e_{00}$,
respectively. The squared angular infidelity is $o(p)$, so the
tensor-power trace-norm error on any $m\le N$ active sites is
$2\sqrt{m\,o(p)}=o(1)$. This follows by applying
$1-x^m\le m(1-x)$ to the squared inner product. Expand each mixture
over its common flag patterns to obtain the same unconditional bound.

The resulting two outputs use common independent orthogonal flags of
total probability $(1+\lambda_0)p$ per site and pure active vectors
$e_{11},\psi_t$. Starting from $N$ pure sites, one common channel
samples those flags independently and replaces the flagged sites.
In the reverse direction, project each site onto the active space or
its flags and replace each flag by $e_{11}$. The label-zero error is zero,
and the label-one half trace error is at most
$|\sin(\sqrt d\,t)|\sqrt{N(1+\lambda_0)p}$ by convexity and the same
angular estimate. The remaining pure tensor pair has overlap
$\cos(\sqrt d\,t)^N\to e^{-d\xi/2}$. Its span is isometric to the
qubit pair of the same Gram matrix, with an arbitrary output on the
orthogonal complement. Convergence of the two qubit pairs closes both
simulations, including the coincident limiting pair at $\xi=0$.

For the retained return, the upper population of
$\operatorname{Tr}_E Y$ is $p(1+d)+o(p)$. Indeed, the upper block of
the triangular return contributes $p\operatorname{Tr}B$ and
$s^2\operatorname{Tr}(LL^*)$, while its cross term has
$\operatorname{Tr}(\sqrt B L^*)=\operatorname{Tr}C^*=0$ by cyclicity.
The retained off-diagonal is
$kts\operatorname{Tr}(\sqrt B\sqrt F)+s^2\operatorname{Tr}(L\sqrt F)
=kt+o(t)$. Here $\operatorname{Tr}(L\sqrt F)/t\to0$ by the limit of $L/t$.
The same off-diagonal expansion holds for $P$, whose upper population
is $p$. Taking each determinant shows that the small eigenvalues are
$p\lambda_i+o(p)$, and the dominant eigenvectors both have expansion
$|1\rangle+kt|0\rangle+o(t)$. Compare both eigenbases to that of $P$.
Each corresponding eigenvector has squared angular infidelity $o(p)$.
Expanding products over the two eigenvalue labels and applying the
pure-state estimate just used gives trace error $o(1)$ on $N$ sites.
Replacing the small weights by $p\lambda_i$ costs at most $No(p)$.
Measurement in that common basis followed by counting is exactly
reversible on the diagonal product pair by uniform placement of the
successes given the count. The laws $\operatorname{Bin}(N,p\lambda_i)$
converge in total variation to the stated Poisson laws by pointwise
probability convergence and normalization. At $\xi=0$ the mean bound
suffices, even if $N$ remains bounded. The inverse channel clips the
Poisson counts beyond $N$, whose limiting mass is zero. This proves
the two retained simulations. The loss statement follows from §640.

## 648. All-prior testing and exact reverse deficiency

**theorem 648.1.** Let $P_i(j)$ denote the two Poisson masses in
Theorem 647.1. Uniformly for prior $\pi\in[0,1]$ on label zero, the
limiting full and retained optimal binary errors are respectively
$$
R_Q(\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)e^{-d\xi}}}{2},
\qquad
R_C(\pi)=\sum_{j\ge0}\min\{\pi P_0(j),(1-\pi)P_1(j)\}.
$$
For every $\xi>0$ the limiting reverse deficiency of the actual
retained experiment is strictly positive. With the pure target Bloch
vectors $u_i$ of the limiting experiment, its attained value is
$$
\delta(\xi)=\frac12
\max_{\|w_0\|+\|w_1\|\le1}
\left[\sum_i w_i\cdot u_i-
\sum_{j\ge0}\|P_0(j)w_0+P_1(j)w_1\|\right].
$$

The spectral effect of the prior-weighted pure difference gives the
first error formula. Pointwise likelihood comparison gives the second.
Simulations alter each conditional effect probability by at most their
half trace error, proving the prior-uniform limit. At
$\pi=(1+e^{d\xi})^{-1}$ one has
$P_1(j)/P_0(j)=e^{-d\xi}(\lambda_1/\lambda_0)^j\ge\pi/(1-\pi)$.
Hence $R_C(\pi)=\pi>R_Q(\pi)$. Pulling the pure test back through a
candidate reverse channel proves
$\delta(\xi)\ge\pi-R_Q(\pi)>0$.

A preparation from the count register chooses a Bloch vector $v_j$ in
the closed unit ball for each count. Its means under the two labels
are $\sum_j P_i(j)v_j$. The set of these pairs is compact and convex
by countwise compactness and uniform control of the two probability
tails. The objective is half the minimum maximum Euclidean mismatch
from $u_0,u_1$. Its dual norm is the sum of the two vector norms.
Finite-dimensional minimax yields the displayed dual by optimizing
its support pointwise over each $v_j$. The minimum and the dual
maximum are attained. By composing with the common CPTP simulations
of Theorem 647.1 and using contraction and the triangle inequality,
the finite physical reverse deficiencies converge to this value.
The physical forward deficiency is zero at every finite copy number.

The limiting root fidelities are $e^{-d\xi/2}$ on the full pair and
$\exp[-\xi(\sqrt{\lambda_1}-\sqrt{\lambda_0})^2/2]$ on the retained pair,
by the pure overlap and the series for the Poisson root fidelity.
They are also limits for the actual pairs by the two-direction
simulations and continuity in trace distance. The Poisson root
fidelity $H$ strictly exceeds $c=e^{-d\xi/2}$ at $\xi>0$ since
$(\sqrt{\lambda_1}-\sqrt{\lambda_0})^2<d$. An exact forward channel
between the limit experiments follows by using two auxiliary unit
vectors $a_i$ with overlap $c/H$. The vectors
$\sum_j\sqrt{P_i(j)}\,|j\rangle\otimes a_i$ have the target Gram
matrix. Embed the pure pair by its span isometry and measure the
count. Each count effect compressed to the two-dimensional pure
span is positive definite, because $P_i(j)>0$ and the auxiliary
vectors are linearly independent. If the count likelihood test
assigns at least one count to each decision, its effect and
complement are both positive definite on this span. The unique
pure Helstrom effect for $0<\pi<1$ is a projection, since the
prior-weighted pure difference has two nonzero eigenvalues of
opposite signs. A constant count decision also has strictly higher
risk than the pure test. Thus $R_C(\pi)>R_Q(\pi)$ holds for every
interior prior when $\xi>0$.

## 649. Sharp small and large intensity laws for the same comparison

**theorem 649.1.** As $\xi\downarrow0$ the exact reverse deficiency satisfies
$$
\delta(\xi)=\tfrac12\sqrt{d\xi}-\tfrac14d\xi+O(\xi^{3/2}).
$$
Its large-intensity exponent after the finite-intensity limit is
$$
\lim_{\xi\to\infty}-\xi^{-1}\log\delta(\xi)=
C_P:=\max_{0\le s\le1}
\{s\lambda_0+(1-s)\lambda_1-\lambda_0^s\lambda_1^{1-s}\}.
$$

Put $D=\sqrt{1-e^{-d\xi}}$ and $b=e^{-d\xi/2}$. Choose Bloch
coordinates so that the pure targets are $(b,-D)$ and $(b,D)$.
A midpoint preparation gives error $D/2$. For a minimizing
preparation with error at most that bound, its count-zero vertical component is
$O(\sqrt\xi)$, since the probability of a nonzero count is $O(\xi)$
under either label and the vertical errors are bounded by $D$.
The difference between its output vertical means is at most
$d\xi+O(\xi^{3/2})$. To see this, subtract the common count-zero
vertical component from every term in the output difference, using
zero total probability difference. The count-one probability
difference is $d\xi+O(\xi^2)$ and the two count tails from two onward
have combined mass $O(\xi^2)$. At least one vertical absolute error is
then at least $D-d\xi/2-O(\xi^{3/2})$, giving the lower bound.

For the upper bound use $q_i=1-P_i(0)$, $\bar q=(q_0+q_1)/2$.
Prepare $(0,1)$ on each nonzero count and
$(\sqrt{1-y^2},y)$ at zero, with $y=-\bar q/(1-\bar q)$.
The two mean vertical components are $(q_i-\bar q)/(1-\bar q)$.
The vertical errors have common magnitude
$D-(q_1-q_0)/(2(1-\bar q))=D-d\xi/2+O(\xi^2)$.
The horizontal errors are $O(\xi)$. Consequently the Euclidean error
is its vertical magnitude plus $O(\xi^{3/2})$, by rationalizing
the square root. This proves the matching coefficient after division
by two.

For the upper tail of intensity, the equal-prior Poisson error has
exponent $C_P$. The Chernoff bound is attained at exponential scale by
a single count nearest $\xi d/\log(\lambda_1/\lambda_0)$, where the two
Poisson rate functions agree by Stirling's formula. This crossing
equals the stationary tilted mean
$\lambda_0^s\lambda_1^{1-s}$ of the Chernoff expression.
The latter expression is bounded by $(1-s)d$ and is zero at $s=0$,
so $C_P<d$. The full equal-prior error has exponent $d$ by
Theorem 648.1. The equal-prior risk gap lower bounds $\delta$.
The retained likelihood test followed by preparing the inferred
pure target gives $\delta\le2R_C(1/2)$. These two bounds give the
claimed iterated intensity exponent.

## 650. Sources and verification

This application starts with the physical attaining sequence and
gap-dependent triangular estimate of Theorem 640.1. Continuation III
§§245–251 uses a different physical flagged family and already gives
Poisson times pure-state experiments and a reverse deficiency
characterization there. The present joint experiment drops its common
rare flags by an explicit common channel, while the actual retained
pair has only informative counts. The binomial point probabilities
used in §647 are supplied by Mathlib's
`ProbabilityTheory.binomial_tendsto_poissonPMFReal_atTop`.
The main library's physical Helstrom gap and compact threshold laws
supply related finite-matrix infrastructure. The direct check uses
700-decimal physical square roots of the original $4\times4$ matrices,
six parameter points and the small-intensity preparation. The displayed
estimates prove the stated continuum limits. Independent GPT Pro
checked the Cholesky, retained marginal, simulations and the two
intensity asymptotics. The source square-root and entropy inputs are
those of (638.1), §639 and Theorem 640.1. The unrestricted ordinary
Petz coefficient-six question remains open.
[Yang v2](https://arxiv.org/abs/2609.33815v2) · [Guţă–Kahn](https://arxiv.org/abs/quant-ph/0512075) · [Tsang v5](https://arxiv.org/abs/2103.08532v5)

## 追加锚（本行以下为增补区）

## 651. A strict coefficient-six bound with spectrally compatible supports

Let $T=\operatorname{Tr}_E$ be the actual partial trace. Fix a basis of
the retained space and use the physical density matrices
$$
P=T\rho,\qquad \rho_{ii}=p_i A_i,\qquad
\sigma=\operatorname{diag}_i(q_i B_i),\qquad Q=T\sigma=\operatorname{diag}_i(q_i).
$$
Use natural logarithms. The $A_i,B_i$ are normalized environmental
densities, $q_i>0$, and
$\operatorname{supp}A_i\subseteq\operatorname{supp}B_i$ for $p_i>0$.
A zero $p_i$ forces the corresponding source and return rows and columns
to vanish, so active coordinates suffice. Write $\rho^d,P^d$ for the two
retained dephasings and set
$$
\begin{aligned}
d&=D(\rho\Vert\rho^d)-D(P\Vert P^d),&
a&=\sum_i p_iD(A_i\Vert B_i),\
b&=\sum_i p_i\|\sqrt{A_i}-\sqrt{B_i}\|_2^2,&
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{aligned}
$$
The block entropy chain rule gives $\Delta=d+a$, and data processing
gives $d\ge0$.

Let $S=\bigoplus_i |i\rangle\otimes\operatorname{supp}A_i$ on the active
coordinates, $J$ its inclusion, $Z=\operatorname{diag}_i(A_i)|_S$,
and $M=J^*(P\otimes I)J$. The operator $Z$ is strictly positive on
$S$. Denote the actual ordinary return by $Y$ and the intermediate
ordinary return with reference $\operatorname{diag}_i(q_i A_i)$ by $Y_s$.

**Theorem 651.1 (Entropy and recovery under a support commutation
condition).** If $[Z,M]=0$, then
$$
D(\rho\Vert Y_s)\le d,qquad
\|\rho-Y\|_1\le\sqrt{2d}+\sqrt{b(4-b)}.
$$
In particular
$$
\Delta-\frac{\|\rho-Y\|_1^2}{6}
\ge a-b+\frac{(2\sqrt d-\sqrt{2b})^2}{6}.
$$
For $\Delta>0$ the score is strictly below six. These statements hold
in arbitrary finite retained and environmental dimensions, with no
spectral-floor assumption.

Positive semidefiniteness of $\rho$ implies that any vector in the
kernel of a diagonal block has zero quadratic form and is killed by
$\rho$. Thus $\rho$ is supported on $S$. The retained $q_i$ cancel in the
ordinary Petz formula, giving $(Y_s)_{ij}=P_{ij}\sqrt{A_i}\sqrt{A_j}$.
On $S$ this is $Z^{1/2}MZ^{1/2}$. Let
$P_\epsilon=(1-\epsilon)P+\epsilon I/m$ on the $m$ active retained
coordinates. Put $M_\epsilon=J^*(P_\epsilon\otimes I)J$ and
$Y_{s,\epsilon}=Z^{1/2}M_\epsilon Z^{1/2}$. The latter has trace one
by normalization of all $A_i$. The compression is unital and
$M_\epsilon=(1-\epsilon)M+\epsilon I_S/m$ commutes with $Z$.
Operator concavity of log under that compression gives
$$
\log Y_{s,\epsilon}=\log Z+\log M_\epsilon
\ge\log Z+J^*(\log P_\epsilon\otimes I)J.
$$
Taking the trace against $\rho$ bounds $D(\rho\Vert Y_{s,\epsilon})$
above by
$$-S(\rho)+\sum_i p_i S(A_i)-\operatorname{Tr}(P\log P_\epsilon).$$
Lower semicontinuity as $\epsilon\downarrow0$ gives the claimed
bound because $S(\rho^d)=H(p)+\sum_i p_i S(A_i)$ and $S(P^d)=H(p)$.
The limit $\operatorname{Tr}(P\log P_\epsilon)=-S(P)$ holds on the
support of $P$, including singular $P$.

The two unit Hilbert–Schmidt amplitudes
$U_A=\operatorname{diag}_i(\sqrt{A_i})\sqrt{P\otimes I}$
and $U_B=\operatorname{diag}_i(\sqrt{B_i})\sqrt{P\otimes I}$ have row
states $Y_s,Y$ and satisfy $\|U_A-U_B\|_2^2=b$. The identity
$$
U_AU_A^*-U_BU_B^*=
\tfrac12\bigl[(U_A-U_B)(U_A+U_B)^*+
(U_A+U_B)(U_A-U_B)^*\bigr]
$$
and Schatten Hölder give $\|Y_s-Y\|_1\le\sqrt{b(4-b)}$. The entropy
bound and Pinsker give $\|\rho-Y_s\|_1\le\sqrt{2d}$. Relaxing the second
term to $2\sqrt b$ and completing the square as in (632.2) proves
the slack. If $b>0$, then $a>b$ by the strict spectral affinity bound
(632.3) for some occupied $i$. If $b=0$, Pinsker gives
$\|\rho-Y\|_1^2\le 2\Delta$. In both cases the score is strict on
positive loss.

## 652. Exact support criterion and unequal-rank coherent inputs

**Proposition 652.1.** Let $E_i(s)$ be the environmental spectral
projection of $A_i$ at $s>0$. The condition in Theorem 651.1 holds
exactly when
$$
E_i(s)E_j(t)=0
\quad\text{whenever }P_{ij}\ne0\text{ and }s,t>0\text{ are unequal}.
$$
If each off-diagonal $P_{ij}$ is nonzero on the occupied coordinates,
it is also equivalent to a common positive environmental operator
$W$ on the span of the supports, with each support reducing $W$ and
$A_i$ equal to its compression of $W$.

Indeed the $(i,j)$ block of the commutator, restricted to the two
spectral spaces, is $P_{ij}(s-t)E_i(s)E_j(t)$. For the complete
coherence graph, the spans of the ranges at distinct eigenvalues
are therefore mutually orthogonal. Let $W$ act by $s$ on each span
at eigenvalue $s$. The reverse follows from orthogonality of the
spectral projections of $W$. On a noncomplete graph, the condition
constrains only edges and the global $W$ need not exist.

An original special case uses common weights $w_l$ and mutually
orthogonal environmental sectors $E_l$. In sector $l$ each $A_i$
is $w_l|v_{il}\rangle\langle v_{il}|$. The vectors across retained
coordinates may have nonzero overlap in the same sector. The
condition is also possible with different conditional ranks. For
instance, on $\mathbb C^5$ put $v=(e_0+e_2)/\sqrt2$ and take
$$
 A_0=\tfrac12(|e_0\rangle\langle e_0|+|e_1\rangle\langle e_1|),
 \qquad
 A_1=\tfrac12|v\rangle\langle v|+
       \tfrac14(|e_3\rangle\langle e_3|+|e_4\rangle\langle e_4|).
$$
The rank-two and rank-three conditionals are noncommuting. Their
unequal positive spectral spaces are orthogonal. With $p_0=p_1=1/2$,
choose the source cross block
$$
\rho_{01}=\sqrt{p_0p_1}\sqrt{A_0}L\sqrt{A_1},\qquad
L=\epsilon|e_0\rangle\langle v|+\eta|e_1\rangle\langle e_3|,
\quad 0<\epsilon,\eta<1.
$$
The Schur test for positivity uses $\|L\|=\max(\epsilon,\eta)<1$.
The first term gives $P_{01}=\epsilon/(4\sqrt2)$, and the second
couples orthogonal directions at distinct positive eigenvalues in the source. Any
faithful conditional reference $B_i$ gives the stated supported
physical class.

## 653. A faithful failure of the intermediate entropy inequality

**Proposition 653.1.** For the physical partial trace onto a qubit
there are faithful sources and faithful retained-diagonal references
$\sigma=\rho^d$ with $D(\rho\Vert Y_s)>d$.

Use two classical environmental flags and take the actual source
as their direct sum of retained blocks
$$
\begin{pmatrix}1/8&2t\\2t&1/4\end{pmatrix},\qquad
\begin{pmatrix}3/8&-t\\-t&1/4\end{pmatrix}.
$$
They are positive for $0<t<1/(8\sqrt2)$ and have total trace
one. Their sum is the actual retained density with diagonal $1/2,1/2$
and cross entry $t$. Take $\sigma=\rho(0)$. The ordinary return has
unchanged diagonal and cross entries $t\sqrt2/4,t\sqrt6/4$ on its
two flags by the physical formula in §651.

The Hessian of $\operatorname{Tr}(A\log A)$ gives a coefficient
$L(x,y)|z-z'|^2$ for the relative entropy of two blocks at
common diagonal $(x,y)$ and cross entries $tz,tz'$. Here
$L(x,y)=(\log x-\log y)/(x-y)$ and $L(x,x)=1/x$. This follows
from the Bregman identity and the log resolvent. The remainder
after the quadratic term is $O(t^4)$ because conjugation by the
retained sign changes $t$ to $-t$ simultaneously in both blocks.
Thus
$$
\lim_{t\downarrow0}\frac{D(\rho(t)\Vert Y_s(t))-d(t)}{t^2}
=2+(1-8\sqrt2)\log2+(3+4\sqrt6)\log(3/2).
$$
It exceeds $203/10000$ using
$\sqrt2<1.415$, $\sqrt6>2.449$, $\log2<0.694$ and
$\log(3/2)>0.405$. For $z=(x-1)/(x+1)$ and $x>1$, the first $n$ terms of
$2\sum_{j\ge0}z^{2j+1}/(2j+1)$ give a lower bound on $\log x$
with remainder at most $2z^{2n+1}/((2n+1)(1-z^2))$. Three terms
at $x=2$ give the upper bound $23581/34020<347/500$. Two terms at
$x=3/2$ give the lower bound $152/375>81/200$. Squaring the radical
brackets and using the signs of the two coefficients gives the strict
rational lower bound $203/10000$. The source conditionals have
unequal eigenvalues on overlapping flag directions, with nonzero
retained coherence. This proves the strict intermediate
relative-entropy obstruction on a physical faithful pair.

## 654. Sources and verification

The conditional entropy chain rule and the trace-norm comparison
extend §632. The new intermediate entropy bound uses log Jensen on
the actual active carrier and the exact support condition of
Proposition 652.1. The faithful flag example evaluates the
intermediate entropy on the same recovery channel outside that
condition. Its logarithm and square-root inequalities have a direct
rational replay. The physical bound in Theorem 651.1 is an estimate
for this spectrally compatible class. The unrestricted ordinary
Petz constant $C(2)$ remains open.
[Petz, sufficiency of channels](https://doi.org/10.1093/qmath/39.1.97) · [Yang v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 655. A coherent collapsed reference over a tracial environmental algebra

Fix a faithful retained qubit $P=\begin{pmatrix}p&h\\h&q\end{pmatrix}$ with $p+q=1$ and $0<h<\sqrt{pq}$. A retained diagonal unitary covers any phase of the off-diagonal entry. Use natural logs and the full trace norm. Let $\omega$ be a faithful environmental density and $\mathcal A$ a unital finite-dimensional matrix algebra commuting with it. Then $\varphi(X)=\operatorname{Tr}\omega X$ is a normalized trace on $\mathcal A$. Use Hermitian $U,V$, arbitrary $W$ in $\mathcal A$, and Hermitian $D\in M_2(\mathcal A)$, with $\varphi(U)=\varphi(V)=\varphi(W)=0$ and $\varphi(D_{ij})=0$ for all entries. Tensor identities in retained matrices are suppressed. Put
$$
\begin{gathered}
 B=I+tU,\quad C=tW,\quad F_t=I+tV,\quad
 M_t=\begin{pmatrix}B&C\\C^*&F_t\end{pmatrix},\quad
 Q_\tau=\operatorname{diag}(1-\tau,\tau),\\
 \rho_t=(I_2\otimes\omega)(P+tD),\qquad
 \sigma_{t,\tau}=(Q_\tau^{1/2}\otimes\omega^{1/2})M_t
                  (Q_\tau^{1/2}\otimes\omega^{1/2}).
\end{gathered}
$$
For sufficiently small $t$ and $0<\tau<1$ these states are faithful and their actual partial traces are $P,Q_\tau$. The channel is the partial trace over the environment, with Stinespring map $|i,j\rangle\mapsto |i\rangle\otimes|j\rangle$. The ordinary return is
$$
 Y_{t,\tau}=\sqrt{\sigma_{t,\tau}}\bigl((Q_\tau^{-1/2}P Q_\tau^{-1/2})\otimes I\bigr)\sqrt{\sigma_{t,\tau}}.
$$
Cyclicity and $\operatorname{Tr}_E\sigma_{t,\tau}=Q_\tau$ give $\operatorname{Tr}Y_{t,\tau}=1$. Use $e=\|\rho_t-Y_{t,\tau}\|_1$ and $\Delta=D(\rho_t\Vert\sigma_{t,\tau})-D(P\Vert Q_\tau)$.

Write $K_P(X)=\int_0^1P^s X P^{1-s}\,ds$ and $\mathcal T_P=K_P^{-1}$, acting on the retained indices. Use $\langle X,Z\rangle=\operatorname{Re}\varphi\operatorname{Tr}_R(X^*Z)$. Define
$$
\begin{aligned}
 A_0&=\operatorname{diag}(U,V),&
 L&=\begin{pmatrix}U/2&W\\0&V/2\end{pmatrix},&
 E_1&=D-LP-PL^*,\\
 \mathcal Q&=\langle D,\mathcal T_P D\rangle-2\langle D,A_0\rangle+
  \varphi\operatorname{Tr}_R(PA_0^2)+2q\varphi(W^*W),&
 C_P&=2+4q+4h^2/q=6-4\det(P)/q.
\end{aligned}
$$

**Theorem 655.1 (Sharp quantum amplification at the collapsed ordinary return).** One has $\mathcal Q\ge0$ and
$$
 \bigl(\varphi\operatorname{Tr}_R|E_1|\bigr)^2\le (C_P/2)\mathcal Q.
\tag{655.1}
$$
For $\mathcal Q>0$, the iterated limit as $\tau\downarrow0$ and then $t\to0$ of $e^2/\Delta$ equals $2(\varphi\operatorname{Tr}_R|E_1|)^2/\mathcal Q$. The same conclusion holds on joint paths with $\sqrt{\tau}(1+|\log\tau|)=o(|t|)$. At fixed $P$ the error tends to zero uniformly for bounded coefficient norms and $\mathcal Q$ bounded below by a positive constant, including varying environmental dimensions and faithful $\omega$ without a common spectral floor. The upper value $C_P$ is attained in the limit by the physical family in §658.

To obtain the expansion, use $S_t=F_t-C^*B^{-1}C$ and the triangular factor
$$
 K_t=\begin{pmatrix}\sqrt B&B^{-1/2}C\\0&\sqrt{S_t}\end{pmatrix},
 \qquad K_t^*K_t=M_t .
$$
For fixed $t$, the square-root quotient $\sqrt{\sigma_{t,\tau}}(Q_\tau^{-1/2}\otimes I)$ tends to $(I\otimes\sqrt\omega)K_t$. In the entropy difference the terms from $\log\omega$ cancel by the block factorization, and the terms from $\log Q_\tau$ cancel using the actual marginals. The limiting loss is
$$
 \Delta_0(t)=\varphi\operatorname{Tr}_R[(P+tD)\log(P+tD)]
 -\operatorname{Tr}_R(P\log P)
 -\varphi[(pI+tD_{00})\log B+(qI+tD_{11})\log S_t].
$$

Here are uniform error bounds for these limits. Put $a=\sqrt{\tau/(1-\tau)}$ and factor out $1-\tau$ and $\omega$ from the reference matrix. In the remaining bracket $\begin{pmatrix}B&aC\\aC^*&a^2F_t\end{pmatrix}$ the low invariant graph $[aG;I]$ solves
$$
 BG+C=a^2G(C^*G+F_t).
$$
For fixed coefficient norm bounds, take a common sufficiently small range $|t|\le t_0$ and $0<a\le a_0$. The map $G\mapsto -B^{-1}C+a^2B^{-1}G(C^*G+F_t)$ is a contraction of Lipschitz constant $O(a^2)$ on an invariant operator ball of radius a fixed multiple of $|t|$. This gives $G=O(|t|)$ and $G=-B^{-1}C+O(a^2|t|)$. Set $H=(I+a^2GG^*)^{-1/2}$ and $N=(I+a^2G^*G)^{-1/2}$. Both equal $I+O(a^2t^2)$. The unitary graph rotation is
$$
 \mathcal U=\begin{pmatrix}H&aGN\\-aG^*H&N\end{pmatrix}.
$$
After rotation the reference bracket is $\operatorname{diag}(B_h,a^2 S_l)$. Compression against the first column gives $B_h=B+O(a^2t^2)$. The low compression gives
$$
\begin{aligned}
 S_l&=N(G^*BG+G^*C+C^*G+F_t)N\\
    &=N\bigl(S_t+(G+B^{-1}C)^*B(G+B^{-1}C)\bigr)N
     =S_t+O(a^2t^2).
\end{aligned}
$$
Both positive brackets stay in one fixed positive spectral interval. For matrices bounded below by $b_0I>0$, the resolvent formula gives a logarithm Lipschitz bound $1/b_0$. For the square root, the difference $Z=X^{1/2}-Y^{1/2}$ solves $X^{1/2}Z+ZY^{1/2}=X-Y$. The exponential-integral solution bounds its norm by $\|X-Y\|/(2\sqrt{b_0})$.

Write $A_h=HB_h^{1/2}H$ and $A_l=NS_l^{1/2}N$. These equal $B^{1/2}+O(a^2t^2)$ and $S_t^{1/2}+O(a^2t^2)$. Conjugating the diagonal square roots by $\mathcal U$ and dividing the low column by $a$ gives the quotient
$$
 \begin{pmatrix}
 A_h+a^3GA_lG^*&-A_hG+aGA_l\\
 -aG^*A_h+a^2A_lG^*& A_l+aG^*A_hG
 \end{pmatrix}.
$$
Inserting the estimate for $G$ proves the quotient error $O(a|t|)$ relative to $K_t$. For the logarithm, the positive-interval estimates compare the unrotated brackets to $\log B$ and $2\log a+\log S_t$ up to $O(a^2t^2)$. Since $\|\mathcal U-I\|=O(a|t|)$, conjugating the block logarithm incurs $O(a|t|(1+|\log a|))$. The unrotated scalar contributions $\log(1-\tau)$ on both coordinates and $2\log a$ on the low coordinate are exactly $\log Q_\tau$, using $(1-\tau)a^2=\tau$. Their expectation is $\operatorname{Tr}_R(P\log Q_\tau)$ and cancels the corresponding marginal term. Commutation with $\omega$ and the trace-one normalization give $|\Delta-\Delta_0(t)|=O(a|t|(1+|\log a|))$. The quotient bound gives $O(a|t|)$ error in the return norm by multiplication on the two sides of $P$. The operator estimates and these trace estimates are uniform in the environmental dimension and base density at fixed $P$ and fixed bounds on the four coefficient norms.

The expansions $K_t=I+tL+O(t^2)$, $\log B=tU-t^2U^2/2+O(|t|^3)$, and $\log S_t=tV-t^2(V^2/2+W^*W)+O(|t|^3)$ give $\Delta_0(t)=t^2\mathcal Q/2+O(|t|^3)$ by the entropy Hessian $\mathcal T_P$. The return norm at the collapsed endpoint is $|t|\varphi\operatorname{Tr}_R|E_1|+O(t^2)$. These errors prove the claimed passage to the positive-loss ratios once (655.1) holds.

## 656. Exact deficit of the joint sign test

**Proposition 656.1 (Noncommuting sign-test deficit).** Put $F=|0\rangle\langle0|$, $\nu=p-\operatorname{Tr}_R(FK_P(F))$, $J=K_P(F)-(FP+PF)/2$, and $Z=D-K_P(A_0)$. Then
$$
\begin{aligned}
 \mathcal Q&=\langle Z,\mathcal T_P Z\rangle+\nu\varphi((U-V)^2)+2q\varphi(W^*W),\\
 E_1&=Z+J\otimes(U-V)-(|0\rangle\langle1|\otimes W)P
                         -P(|1\rangle\langle0|\otimes W^*).
\end{aligned}
$$
For a Hermitian $H$, define $C_H=\operatorname{Tr}_R(JH)$, $B_H=(PH)_{10}$, and
$$
 \Gamma(H)=\langle H,K_P(H)\rangle+\varphi(C_H^2)/\nu
                           +(2/q)\varphi(B_H^*B_H).
$$
Write $H=I\otimes H_0+X\otimes H_x+Y\otimes H_y+Z_R\otimes H_z$ in the retained Pauli matrices. Set $r=\sqrt{(p-q)^2+4h^2}$, $\theta=r/\operatorname{atanh}r$, and $S=C_P/2$. For every Hermitian involution $H\in M_2(\mathcal A)$,
$$
 S-\Gamma(H)=2q\varphi(H_0^2)
 +(1-\theta+2h^2/q)\varphi(H_y^2)
 +(2/q)\varphi((hH_x-qH_z)^2).
\tag{656.1}
$$

For the completed square use $K_P(I)=P$ and self-adjointness to expand $\langle Z,\mathcal T_P Z\rangle$ as $\langle D,\mathcal T_P D\rangle-2\langle D,A_0\rangle+\langle A_0,K_P(A_0)\rangle$. In $\varphi\operatorname{Tr}_R(PA_0^2)-\langle A_0,K_P(A_0)\rangle$, write $A_0=I\otimes V+F\otimes(U-V)$. The $V^2$ and mixed terms cancel by $\operatorname{Tr}_R K_P(F)=p$ and environmental traciality. The remaining coefficient on $\varphi((U-V)^2)$ is $p-\operatorname{Tr}_R(FK_P(F))=\nu$. Also $K_P(A_0)-(A_0P+PA_0)/2=J\otimes(U-V)$, which gives the residual. In the eigenbasis of $P$, $K_P$ acts on off-diagonal entries by the logarithmic mean of the two eigenvalues. Thus with $\mathbf n=(2h,0,p-q)/r$ one obtains $\nu=(1-\theta)n_x^2/4>0$ and $J=-(1-\theta)(Z_R-n_z\,\mathbf n\cdot\boldsymbol{\sigma})/4$. This shows $\mathcal Q\ge0$. The three quadratic Cauchy–Schwarz inequalities give $|\varphi\operatorname{Tr}_R(HE_1)|^2\le\mathcal Q\Gamma(H)$, using the functional $-2\operatorname{Re}\varphi(B_HW)$ in the $W$ term.

The first two terms of $\Gamma(H)$ are
$$
 \varphi\!\left[H_0^2+2H_0(2hH_x+(p-q)H_z)+H_x^2+H_z^2+\theta H_y^2\right].
$$
Also $B_H=h(H_0+H_z)+q(H_x+iH_y)$. The retained identities $X_i^2=I$ and $X_iX_j=iX_k$ for cyclic $(i,j,k)$ give $\sum_\alpha H_\alpha^2=I$ and $\{H_0,H_i\}+i[H_j,H_k]=0$ for cyclic $i,j,k$. Taking the environmental trace eliminates the commutators and gives $\varphi(H_0H_i)=0$. Substituting these identities into $\Gamma(H)$ gives (656.1). Choose the Helstrom sign of $E_1$ and extend by $+I$ on the kernel. It is a Hermitian involution in the same algebra and attains the full trace norm, proving (655.1).

At equality in (655.1) with $\mathcal Q>0$, faithfulness and the deficit force $H=((qX+hZ_R)/\sqrt{q^2+h^2})\otimes J_E$ for an environmental Hermitian involution $J_E$. Each nonnegative term in (656.1) is bounded by half the score deficit $C_P-2(\varphi\operatorname{Tr}_R|E_1|)^2/\mathcal Q$. This conclusion concerns the signed test on the joint carrier.

## 657. The same constant for general tracial qubit quadratic estimates

**Theorem 657.1 (Tracial amplification of a qubit trace-norm inequality).** Let $Q$ be a positive semidefinite quadratic form on a finite real vector space, let $L$ map that space real linearly to Hermitian $2\times2$ matrices, and assume $L$ vanishes on $\ker Q$. The optimal scalar constant in $\|L(v)\|_1^2\le c Q(v)$ is also the optimal constant over finite normalized tracial amplifications of the variables. In real coordinates these are Hermitian $X_a$ in a finite tracial algebra, with
$$
 Q_\varphi(X)=\sum_{a,b}Q_{ab}\varphi(X_aX_b),\qquad
 L_\varphi(X)=\sum_aL(e_a)\otimes X_a.
$$
Use the norm $\varphi\operatorname{Tr}_R|L_\varphi(X)|$. The same optimal constant holds with every $\varphi(X_a)=0$, allowing the algebra $M_2$ with normalized trace.

To prove this, quotient by the quadratic kernel in real coordinates. For a retained Hermitian test $H$, let $\ell_H(v)=\operatorname{Tr}_R(HL(v))$. The dual quadratic form is $g(H)=\ell_H^TQ^{-1}\ell_H$ on the quotient. Its maximum over Hermitian contractions is the scalar optimal constant by full trace-norm duality. The extreme points are $\pm I$ and the unit Pauli directions. In Pauli coordinates with dual matrix $\mathsf G$, the scalar constant is $\max(\mathsf G_{00},\lambda_{\max}(\mathsf G_{xyz}))$. For the amplified norm take an involutive sign. Quadratic Cauchy–Schwarz bounds its dual value by $\sum_{\alpha,\beta}\mathsf G_{\alpha\beta}\varphi(H_\alpha H_\beta)$. The involution identities just proved eliminate the mixed scalar–Pauli terms and give $\sum_\alpha\varphi(H_\alpha^2)=1$. Diagonalizing the real symmetric three-dimensional block bounds the remaining sum by $c$. For sharpness choose $X_a=v_aZ_E$ with $Z_E$ a normalized traceless Pauli involution. The quadratic form and full norm reproduce the scalar values exactly.

## 658. Attainment with genuinely noncommuting physical blocks

**Proposition 658.1 (A sharp faithful nonclassical path).** Let $d=pq-h^2$, $R^2=q^2+h^2$, $S=1+2R^2/q$, $u_0=q(p-q)-2h^2$, and $w_0=-hR^2/q$. On a two-dimensional environment with $\omega=I/2$, take Pauli $X_E,Z_E$ and set
$$
\begin{aligned}
 U&=u_0Z_E+v_0X_E,& V&=v_0X_E,& W&=w_0Z_E,\\
 D&=d\begin{pmatrix}p-q&h\\h&0\end{pmatrix}\otimes Z_E
       +P\otimes v_0X_E,\qquad v_0\ne0 .
\end{aligned}
$$
Then the limit in Theorem 655.1 attains $C_P$. The reference has noncommuting environmental blocks and a nonzero cross block in the eigenbasis of its retained marginal. For $P=\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix}$, $v_0=1/10$, and $\tau=t^6$, one has
$$
 \Delta=(45/2048)t^2+o(t^2),\qquad
 e=(9\sqrt5/64)|t|+o(|t|),\qquad e^2/\Delta\longrightarrow9/2 .
$$

The common direction $v_0X_E$ cancels in the completed square. The active retained direction $D_Z=d\begin{pmatrix}p-q&h\\h&0\end{pmatrix}$ commutes with $P$, so $\mathcal T_P(D_Z)=P^{-1}D_Z$. Substitution gives $\mathcal Q=h^2R^2S$ and
$$
 E_1=\begin{pmatrix}h^2S&hqS/2\\hqS/2&0\end{pmatrix}\otimes Z_E.
$$
The retained matrix has negative determinant and its full norm is $hRS$. This gives the exact score $2S=C_P$. The environmental commutator of $I+tV$ with $tW$ is $t^2v_0w_0[X_E,Z_E]\ne0$ for $t\ne0$. The faithful marginal $Q_\tau$ has distinct eigenvalues for small $\tau$, and the cross block in that basis is nonzero. The stated path meets the joint rate condition and stays faithful by the positivity of the two perturbed physical brackets.

## 659. Sources and scope

The scalar constant comes from Continuation IV, Theorem 350.1. The new joint identities use the actual coherent return and noncommuting environmental coefficients over a tracial base. The symbolic replay checks the sign-test deficit, sharp quadratic identities and rational fixture. A separate high-precision replay follows the actual faithful finite matrices. Independent GPT Pro verified the joint sign-test deficit, sharpness calculation, and the expanded uniform invariant-graph proof. The hypotheses keep $P$ fixed and control the quadratic loss and coefficients for uniform claims. The unrestricted ordinary Petz constant remains open.
[Yang, arXiv v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 660. Actual collapsed tangent over a fixed noncentral environment

Let $P=\begin{pmatrix}p&h\\h&q\end{pmatrix}>0$ with $p+q=1$ and $h>0$. Let $\omega>0$ be a finite-dimensional environmental density. Let $D,U,V$ be Hermitian, $W$ arbitrary, and impose $\operatorname{Tr}_E D=0$, $\operatorname{Tr}U=\operatorname{Tr}V=\operatorname{Tr}W=0$. Take the actual states
$$
 \rho_t=P\otimes\omega+tD,\qquad
 \sigma_{t,\tau}=(Q_\tau^{1/2}\otimes I)
 \begin{pmatrix}\omega+tU&tW\\tW^*&\omega+tV\end{pmatrix}
 (Q_\tau^{1/2}\otimes I),\qquad Q_\tau=\operatorname{diag}(1-\tau,\tau).
$$
For sufficiently small $t$, their true retained marginals are $P,Q_\tau$, and both states are faithful. The channel is the actual environmental partial trace. All norms below are full, and all logarithms are natural.

**Lemma 660.1 (Physical noncentral quadratic form).** Set $R=P\otimes\omega$, $L_X=D\log_X$, $K_X=L_X^{-1}$, and $S_\omega=D\sqrt{\cdot}_\omega$. Use the Hilbert–Schmidt real pairing, and put
$$
\begin{gathered}
 A=\operatorname{diag}(L_\omega U,L_\omega V),\qquad
 L_1=\begin{pmatrix}S_\omega(U)&\omega^{-1/2}W\\0&S_\omega(V)\end{pmatrix},\\
 \mathcal Q=\langle D,L_R D\rangle-2\operatorname{Tr}(DA)
   +p\langle U,L_\omega U\rangle+q\langle V,L_\omega V\rangle
   +2q\|\omega^{-1/2}W\|_2^2,\\
 E=D-L_1(P\otimes\sqrt\omega)-(P\otimes\sqrt\omega)L_1^*.
\end{gathered}
$$
At fixed faithful data, the entropy loss and full ordinary-return error after first taking $\tau\downarrow0$ have expansions $t^2\mathcal Q/2+O(|t|^3)$ and $|t|\|E\|_1+O(t^2)$. For $\mathcal Q>0$ the iterated limit of the score is $2\|E\|_1^2/\mathcal Q$. The same score limit holds when $\sqrt{\tau}(1+|\log\tau|)=o(|t|)$ with the other data fixed.

Write $B=\omega+tU$, $C=tW$, $F=\omega+tV$, and $S_t=F-C^*B^{-1}C$. Apply the exact invariant graph computation in §655 directly to the blocks $B,C,F$. For fixed faithful $\omega$, those blocks have the common spectral bounds required there after shrinking $|t|$. Thus the quotient tends to the upper triangular $K_t=\bigl(\begin{smallmatrix}\sqrt B&B^{-1/2}C\\0&\sqrt{S_t}\end{smallmatrix}\bigr)$, with error $O(\sqrt{\tau}|t|)$. In particular $K_t^*K_t=\bigl(\begin{smallmatrix}B&C\\C^*&F\end{smallmatrix}\bigr)$, because the upper cross entry is $\sqrt B\,B^{-1/2}C=C$. The limiting return is $K_t(P\otimes I)K_t^*$. Its derivative follows from $K_0=I\otimes\sqrt\omega$, $K_0'=L_1$.

For the entropy use $\log B,\log S_t$ after cancelling the two scalar $\log Q_\tau$ terms against the exact marginal. The joint approximation error is $O(\sqrt{\tau}|t|(1+|\log\tau|))$ by the same tilted graph computation. At $t=0$, $\log R=\log P\otimes I+I\otimes\log\omega$, and all linear terms cancel by the trace conditions. Twice differentiating $\operatorname{Tr}(\omega+tU)\log(\omega+tU)$, whose Hessian is $\langle U,L_\omega U\rangle$, gives $\operatorname{Tr}\omega\,D^2\log_\omega[U,U]=-\langle U,L_\omega U\rangle$. The same holds for $V$. In $\log S_t$ the extra term is $-t^2 L_\omega(W^*\omega^{-1}W)$, whose trace against $\omega$ is $-t^2\operatorname{Tr}(W^*\omega^{-1}W)$. These facts give the displayed $\mathcal Q$ and the score limits. The error constants in this assertion use the fixed spectral floor of $\omega$.

## 661. A coefficient-six exclusion for common diagonal directions

**Theorem 661.1 (Arbitrary noncentral coherence over a common diagonal tangent).** Under Lemma 660.1 with $U=V$ and $\mathcal Q>0$, the actual score limit is at most
$$
 2+4q+4h^2/q=6-4\det(P)/q<6.
$$
There is no commutation hypothesis on $U,W,D$ relative to $\omega$.

Put $Z=D-P\otimes U$ and $T=\omega^{-1/2}W$. The logarithmic derivative satisfies $L_R(P\otimes U)=I\otimes L_\omega(U)$, as seen in a retained eigenbasis. This completes the square to $\mathcal Q=\langle Z,L_R Z\rangle+2q\|T\|_2^2$. By the square-root Sylvester equation, the common diagonal direction in the linear return is $P\otimes U$. The remaining linear return part is $J_W=(|0\rangle\langle1|\otimes T)(P\otimes\sqrt\omega)+\mathrm{adjoint}$.

Take a Hermitian contraction $H$, and put $B_H=((P\otimes\sqrt\omega)H)_{10}$. Its signed pairing with $J_W$ is $2\operatorname{Re}\operatorname{Tr}(B_HT)$ by full matrix trace cyclicity. Weighted Cauchy–Schwarz gives
$$
 |\operatorname{Tr}(HE)|^2\le\mathcal Q\bigl(\langle H,K_R(H)\rangle+(2/q)\|B_H\|_2^2\bigr).
$$
The logarithmic mean is bounded by the arithmetic mean, so the first factor in parentheses is bounded by $\operatorname{Tr}(RH^2)\le1$. Write $B_H=\sqrt\omega X$, $X=hH_{00}+qH_{10}$. The first column of $H$ is a contraction, so $\|X\|^2\le h^2+q^2$. Consequently $\operatorname{Tr} B_H^*B_H=\operatorname{Tr}(\omega XX^*)\le h^2+q^2$. Take the actual joint sign of $E$, giving the bound with the full norm.

## 662. Exact resonance defeats the separate coefficient-two estimate

**Proposition 662.1 (Faithful diagonal-reference resonance witness).** There is a physical retained-qubit family of Lemma 660.1 with $W=V=0$, fixed faithful noncentral $\omega$, and score limit at least $2(1+\ell^2/G)>2$, where
$$
 \ell=\frac4{25}-\frac{6}{25\log4},\qquad
 G=\tfrac12\!\left(\frac{3}{10\log4}-\frac4{25}\right)>0.
$$

First construct directions before balancing the means. Take $P=\bigl(\begin{smallmatrix}1/2&3/10\\3/10&1/2\end{smallmatrix}\bigr)$, with eigenvalues $\lambda_+=4/5,\lambda_-=1/5$, and $\omega=\operatorname{diag}(a,b)$, $a=1/5,b=4/5$. In the retained eigenbasis $F=|0\rangle\langle0|$ has all four entries $f=1/2$. Let $X$ swap the two environmental coordinates. Take direction $A=F\otimes X$, so $U=K_\omega(X)=kX$, $k=(3/5)/\log4$. Denote the two retained-off-diagonal divided differences of $K_R$ for the environmental $(a,b)$ entry by
$$
 K_+=L(a\lambda_+,b\lambda_-)=4/25,\qquad
 K_-=L(a\lambda_-,b\lambda_+)=(3/10)/\log4 ,
$$
where $L$ is the logarithmic mean. Completing the square with $Z=D-K_R(A)$, the reference cost is $G=p\langle U,L_\omega U\rangle-\langle A,K_R A\rangle=2f^2(k-K_+-K_-)$. This uses the diagonal retained multipliers $\lambda_+ k,\lambda_-k$ and the equal moduli $f$. The reference part of the residual after completing the square is $J=K_R(A)-L_1(P\otimes\sqrt\omega)-(P\otimes\sqrt\omega)L_1^*$ at this direction. Its entry from $(-,b)$ to $(+,a)$ is $f(K_+-C_+)$, where
$$
 C_+=k\frac{\sqrt b\,\lambda_-+\sqrt a\,\lambda_+}{\sqrt a+\sqrt b}=\frac{6}{25\log4}.
$$
This follows by applying the Sylvester derivative $S_\omega(U)_{ab}=k/(\sqrt a+\sqrt b)$. Every diagonal entry of $J$ vanishes.

Let $H$ exchange $|+,a\rangle$ and $|-,b\rangle$ and act as identity on the orthogonal complement. The two product eigenvalues of $R$ are equal to $4/25$, so $H$ is an involution commuting with $R$ and $\langle H,K_R H\rangle=1$. It has pairing $\ell$ with $J$. The bound $\log4<3/2$ follows from the first four terms of $e^{3/2}$. It gives $\ell\ne0,G>0$. Choose $Z=K_R(H)$ and scale the whole reference direction by $\ell/G$. Then the quadratic cost and the signed residual are both $1+\ell^2/G$.

To impose the physical marginals, double the environment with a fair direct-sum flag. Use $\omega'=(\omega/2)\oplus(\omega/2)$, each perturbation replaced by $(M/2)\oplus(-M/2)$, and the sign test $H\oplus(-H)$. The two blocks preserve the total quadratic cost and signed residual by homogeneity of the log and square-root derivatives. The means vanish and the actual source and reference remain faithful for sufficiently small $t$. By Lemma 660.1, for instance on $\tau=t^6$, the signed score tends to $2(1+\ell^2/G)$, giving the claimed lower bound on the full score.

## 663. Source and verification

The upper triangular limit and graph estimates extend the computation of §655 to a fixed faithful environmental floor. The separate intermediate coefficient-two statement fails by the exact modular resonance of Proposition 662.1, while Theorem 661.1 bounds the score for all common diagonal directions. Independent GPT Pro checked the Hessian, modular resonance, and the ordered triangular factor in the common diagonal estimate. The 100-digit replay verifies three physical signed scores approaching the analytic lower bound. The full noncentral problem still requires a joint estimate of the diagonal and off-diagonal reference contributions.
[Yang, arXiv v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 664. Exact optimization on one environmental spectral pair

Keep the physical states and iterated or joint limit of Lemma 660.1. The formula of Theorem 664.1 assumes its stated coherent range $h>0$, which gives $0<r<1$. The diagonal case is evaluated below. In environmental eigenbasis, take one off-diagonal pair with weights $a,b>0$, initially $a+b=1$. Restrict all perturbations to this pair. Write $T=D_{ab}$ as a retained $2\times2$ matrix. It can be arbitrary complex because the reverse environmental block is $T^*$. Put $u=U_{ab}$, $v=V_{ab}$, $\alpha=\sqrt{b/a}\,W_{ab}$, $\beta=\sqrt{a/b}\,\overline{W_{ba}}$, $c=\sqrt b/(\sqrt a+\sqrt b)$, and $d=1-c$. Each of these directions has zero environmental partial trace.

**Theorem 664.1 (Exact two-branch physical score).** Let $M(x,y)$ be the logarithmic mean with $M(x,x)=x$. Put
$$
\begin{gathered}
 m=M(a,b),\quad r=\sqrt{(p-q)^2+4h^2},\quad \lambda_\pm=(1\pm r)/2,\quad
 k_1=M(a\lambda_+,b\lambda_-),\quad k_2=M(a\lambda_-,b\lambda_+),\\
 k=k_1+k_2,\qquad \delta=k_1-k_2,\quad
 \zeta=\frac{\sqrt a-\sqrt b}{\sqrt a+\sqrt b},\quad
 g=k+\frac{(mr\zeta-\delta)^2}{m-k},\quad L=m+h^2/q .
\end{gathered}
$$
The optimal score over every positive-loss direction on the pair is
$$
 4\max\left\{m+q+h^2/q,\
     \lambda_{\max}\begin{pmatrix}L&h(b-a)\\h(b-a)&q+g\end{pmatrix}\right\}.
\tag{664.1}
$$
The result includes exact modular resonances. If the active weights in a larger environment sum to $s\le1$, the optimal score is $s$ times (664.1) at the normalized weights $a/s,b/s$.

Let $\mathcal K$ be the positive complex Hilbert–Schmidt map with multipliers $M(a\lambda_i,b\lambda_j)$ on entry $ij$ in the retained eigenbasis, and put $\mathcal F=\mathcal K^{-1}$. The Hessian and derivative of Lemma 660.1 give the cost $\mathcal Q=2\mathcal E$ and return link $R_1$:
$$
\begin{aligned}
 \mathcal E
 &=\langle T,\mathcal F T\rangle
   -\frac2m\operatorname{Re}(\overline{T_{00}}u+\overline{T_{11}}v)
   +\frac1m(p|u|^2+q|v|^2)+q(|\alpha|^2/b+|\beta|^2/a),\\
 R_1&=\begin{pmatrix}pu+h(\alpha+\beta)&h(cu+dv)+q\alpha\\
                      h(du+cv)+q\beta&qv\end{pmatrix}.
\end{aligned}
$$
The first two entries in the reference derivative use the actual square-root Sylvester denominators $\sqrt a+\sqrt b$. The $\alpha,\beta$ factors arise from the ordered upper triangular derivative. The full residual norm is $2\|T-R_1\|_*$, since its only blocks are $T-R_1$ and its adjoint.

Put $F_0=|0\rangle\langle0|$, $Z=T-\mathcal K(\operatorname{diag}(u,v))/m$, and
$$
\begin{gathered}
 \kappa=\frac{h^2(m-k)}{r^2m^2},\quad
 J=\mathcal K(F_0)/m-\begin{pmatrix}p&hc\\hd&0\end{pmatrix},\\
 A_\alpha=\begin{pmatrix}h&q\\0&0\end{pmatrix},\qquad
 A_\beta=\begin{pmatrix}h&0\\q&0\end{pmatrix}.
\end{gathered}
$$
The integral representation of $M$ gives $k<m$ by the strict weighted arithmetic–geometric mean inequality for the two distinct retained eigenvalues. In a retained eigenbasis $F_0$ has off-diagonal squared modulus $h^2/r^2$. Using $\mathcal K(I)=mP$ gives $\mathcal E=\langle Z,\mathcal F Z\rangle+\kappa|u-v|^2+q(|\alpha|^2/b+|\beta|^2/a)$ and
$T-R_1=Z+J(u-v)-A_\alpha\alpha-A_\beta\beta$.
Thus the only quadratic kernel is the common environment direction and it has zero residual.

By nuclear norm duality, optimizing the score gives four times the maximum over unitary $U_0$ of
$$
 \Gamma(U_0)=\langle U_0,\mathcal K U_0\rangle+
  |\langle U_0,J\rangle|^2/\kappa+
  (b/q)|\langle U_0,A_\alpha\rangle|^2+(a/q)|\langle U_0,A_\beta\rangle|^2 .
$$
Each complex quadratic dual optimum is attained by the completed variables above. Remove a scalar phase and write $U_0=\bigl(\begin{smallmatrix}x&y\\-\bar y&\bar x\end{smallmatrix}\bigr)$ with $|x|^2+|y|^2=1$. Its real coordinates are in the basis of $I,J_0,iZ_R,iX_R$, where $J_0=\bigl(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\bigr)$ and $Z_R,X_R$ are Pauli matrices. The real and imaginary coordinates decouple because the maps and matrices in $\Gamma$ are real.

For the real coordinates, the first two terms give $m,g$ on the diagonal and zero cross term. Indeed $\operatorname{Tr}J=0$, $\langle J_0,\mathcal K J_0\rangle=k$, and $\langle J_0,J\rangle=h(\zeta-\delta/(mr))$. For the imaginary coordinates, the first two terms give $m I_2$. To see this, in the retained real eigenbasis, the $\mathcal K$-quadratic value on a real symmetric traceless test with diagonal entries $z,-z$ and off-diagonal $x$ is $mz^2+kx^2$. The symmetric part of $J$ is $(\mathcal K(F_0)_{\rm sym}-m(F_0P+PF_0)/2)/m$, with only eigenbasis off-diagonal entries. They equal $(k-m)(F_0)_{+-}/(2m)$, so the reference correction gives exactly $(m-k)x^2$. The last two terms in $\Gamma$ supply $h^2/q,q,h(b-a)$ as the diagonals and cross entry of the real block. In the imaginary block they supply $h^2/q,q,h$. This last matrix is positive rank one, giving optimal imaginary value $m+q+h^2/q$. This proves (664.1). Positivity of the finite physical states follows for each optimizer at sufficiently small $t$. For a subnormalized active pair, all costs and residuals scale respectively by $s$ in quadratic energy and by $s$ in trace norm when the directions are scaled by $s$. The ratio therefore scales by $s$.

## 665. A logarithmic-mean inequality at every pair

**Lemma 665.1 (Uniform bound on the second branch parameter).** With the notation above, $g\le1/2$, strictly if $a\ne b$. For $a=b$ and $r>0$, $g=r/(2\operatorname{atanh}r)<1/2$.

Swap the environmental labels if needed so $a\ge b$. Write $u_0=\operatorname{atanh}(a-b)$, $v_0=\operatorname{atanh}r$, and $D_0=m-k$, $e_0=mr\zeta-\delta$. The logarithmic means are integrals of $\cosh((u_0\pm v_0)x)$ over $0\le x\le1$, divided by $4\cosh u_0\cosh v_0$. The hyperbolic addition identities and $\int_0^1\sinh(u_0x)\,dx=\zeta\int_0^1\cosh(u_0x)\,dx$ give
$$
\begin{aligned}
 D_0&=\frac{\int_0^1\cosh(u_0x)[\cosh v_0-\cosh(v_0x)]\,dx}
              {2\cosh u_0\cosh v_0},\\
 e_0&=\frac{\int_0^1\sinh(u_0x)[\sinh v_0-\sinh(v_0x)]\,dx}
              {2\cosh u_0\cosh v_0}.
\end{aligned}
$$
For $u_0=0$ the numerator $e_0$ vanishes and the stated value is immediate. For $u_0>0$, integration by parts in both integrals gives
$$
 \frac{e_0}{D_0}=
 \frac{\int_0^1(\cosh(u_0x)-1)\cosh(v_0x)\,dx}
      {\int_0^1\sinh(u_0x)\sinh(v_0x)\,dx}.
$$
This is an average of $\tanh(u_0x/2)/\tanh(v_0x)$ with positive weights. If $u_0\le2v_0$, it is at most one, giving $g\le k+D_0=m$. Otherwise it is at most $u_0/(2v_0)$ by the decrease of $\tanh y/y$. In this case $\cosh v_0-\cosh(v_0x)\le v_0^2(1-x^2)\cosh v_0/2$, by integrating $\sinh y\le y\cosh v_0$ on $v_0x\le y\le v_0$. Inserting this bound into $D_0$ gives
$$
 D_0\le m v_0^2(\coth u_0-1/u_0)/u_0 .
$$
Here the $\cosh(u_0x)$-weighted expectation of $1-x^2$ is $2(\coth u_0-1/u_0)/u_0$, by integration by parts. As $mu_0\coth u_0=1/2$, it follows that $e_0^2/D_0\le(1/2-m)/4$. Since $m<1/2$ for $u_0>0$, both cases give the strict bound.

**Corollary 665.2 (Sharp pair ceiling).** The score in Theorem 664.1 is at most $C_P=6-4\det(P)/q<6$ over the full physical single-pair range. Equality in this ceiling is attainable at $a=b$. The ceiling remains strict for unequal normalized weights.

For the real matrix in (664.1), compare to $S I_2$, $S=1/2+q+h^2/q$. The diagonal slacks are $q+1/2-m$ and $h^2/q+1/2-g$. Their product is at least $h^2$, strictly more than the squared off-diagonal $h^2(b-a)^2$. Thus its top eigenvalue is strictly below $S$. The imaginary value is $m+q+h^2/q\le S$, strictly unless $a=b$. The physical attainability in Theorem 664.1 gives the ceiling at equal weights.

For diagonal faithful $P$ the graph proof of Lemma 660.1 still applies. Here $J=0$, because $\mathcal K(F_0)=mpF_0$, and the two diagonal-reference directions contribute only to the completed source variable. With $k=M(ap,bq)+M(aq,bp)$, the remaining norm dual on an $SU(2)$ unitary is $m|x|^2+(k+q)|y|^2$. Indeed the diagonal multipliers sum to $m$, the off-diagonal multipliers sum to $k$, and the two $W$-cost terms both have only an off-diagonal component, giving $q|y|^2$. Thus the exact score is $4\max\{m,k+q\}\le 2+4q$, since $k\le m\le1/2$. For $P=I/2$, $k=m$ and the exact score is $4(m+1/2)$. This calculation avoids division by the diagonal-direction cost, which vanishes at $h=0$.

## 666. A direct-sum consequence and scope

**Corollary 666.1 (Disjoint pairs).** Suppose the only nonzero environmental entries of the four perturbations lie in a union of pairwise disjoint off-diagonal eigenvector pairs. The physical score of Lemma 660.1 then has the bound $C_P$, even for arbitrary relative coherences and weights among these pairs.

The quadratic loss is a sum of the pair quadratic losses $\mathcal Q_\nu$ by the spectral decomposition of the log derivative, and the residual norm is the sum of the pair trace norms. With $s_\nu$ the environmental mass of each pair, Theorem 664.1 and Corollary 665.2 bound the latter sum by $\sum_\nu \sqrt{s_\nu C_P\mathcal Q_\nu/2}$. Cauchy–Schwarz and $\sum_\nu s_\nu\le1$ give the result. Overlapping pairs share one actual matrix trace norm, so their possible additional amplification remains an open question.

The finite replay checks both complex dual blocks by an exact symbolic calculation and evaluates physical paths and interval bounds at specific pairs. Independent GPT Pro checked the two-branch reduction and the integral proof. Lemma 665.1 supplies the full positive-weight range, including resonance. These are local statements at fixed faithful environmental density; the unrestricted finite-displacement score remains open. [Yang, arXiv v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 667. One physical block dual for arbitrary positive multiplicities

This append extends the single-pair calculation of §§664–665 to a shared complete bipartite support. It resolves the equal-multiplicity part of the overlapping-pair question in §666; it does not change that section's disjoint-pair result. Keep the actual states, full trace norm, natural logarithms and collapsed limit of Lemma 660.1. A retained diagonal unitary makes the coherent entry of $P$ real and positive; the case $h=0$ is included separately below.

Let $m,n\ge1$ and fix a faithful environmental density

$$
 \omega=aI_{E_a}\oplus bI_{E_b}\oplus\omega_s,
 \qquad \dim E_a=m,\quad\dim E_b=n,\quad a,b>0,
 \qquad ma+nb+\operatorname{Tr}\omega_s=1.
$$

Here $\omega_s$ is any faithful spectator block, or is absent; it need not be tracial. The orthogonal spaces $E_a,E_b$ may also be chosen inside one eigenspace when $a=b$. All perturbations vanish except between $E_a$ and $E_b$. Fix orthonormal bases $e_i,f_j$. Orient every link from $E_b$ to $E_a$, and write

$$
\begin{gathered}
 T_{ij}=(I_2\otimes\langle e_i|)D(I_2\otimes|f_j\rangle)\in M_2(\mathbb C),
 \quad u_{ij}=U_{e_i f_j},\quad v_{ij}=V_{e_i f_j},\\
 \alpha_{ij}=\sqrt{b/a}\,W_{e_i f_j},\qquad
 \beta_{ij}=\sqrt{a/b}\,\overline{W_{f_j e_i}}.
\end{gathered}
$$

The reverse $D$ link is $`T_{ij}^*`$, and the reverse $U,V$ entries are the complex conjugates. In contrast $W$ is arbitrary in Lemma 660.1: its two environmental orientations are independent complex variables. The lower retained block is $`W^*`$, which makes the full reference Hermitian without imposing $W_{f_j e_i}=\overline{W_{e_i f_j}}$. Thus all $T_{ij},u_{ij},v_{ij},\alpha_{ij},\beta_{ij}$ are independent complex link data, subject only to the stated adjoint completions.

Use the unnormalized logarithmic mean $\mu=M(a,b)$ and $c=\sqrt b/(\sqrt a+\sqrt b)$, $d_0=1-c$. In a retained eigenbasis of $P$, let $\mathcal K_{a,b}$ multiply entry $kl$ by $M(a\lambda_k,b\lambda_l)$, and put $\mathcal F_{a,b}=\mathcal K_{a,b}^{-1}$. The complex Hilbert–Schmidt pairing is $`\langle X,Y\rangle=\operatorname{Tr}(X^*Y)`$. For each link suppress its indices and define

$$
\begin{aligned}
 \mathcal E(T,u,v,\alpha,\beta)
 &=\langle T,\mathcal F_{a,b}T\rangle
 -\frac2\mu\operatorname{Re}(\overline{T_{00}}u+\overline{T_{11}}v)
 +\frac{p|u|^2+q|v|^2}{\mu}
 +q\left(\frac{|\alpha|^2}{b}+\frac{|\beta|^2}{a}\right),\\
 R_1(u,v,\alpha,\beta)
 &=\begin{pmatrix}
 pu+h(\alpha+\beta)&h(cu+d_0v)+q\alpha\\
 h(d_0u+cv)+q\beta&qv
 \end{pmatrix},\qquad F_{ij}=T_{ij}-R_1(u_{ij},v_{ij},\alpha_{ij},\beta_{ij}).
\end{aligned}
\tag{667.1}
$$

Regard $F=(F_{ij})$ as a map $\mathbb C^2\otimes E_b\to\mathbb C^2\otimes E_a$. No common singular-vector bases for these physical directions are assumed.

**Theorem 667.1 (Shared physical rectangular dual).** For the actual tangent of Lemma 660.1 on this support, every link datum above satisfies the physical marginal constraints and is realized by faithful states for sufficiently small $|t|$. One has

$$
 \mathcal Q=2\sum_{i,j}\mathcal E_{ij},\qquad
 E=\begin{pmatrix}0&F&0\\F^*&0&0\\0&0&0\end{pmatrix},\qquad
 \|E\|_1=2\|F\|_* .
\tag{667.2}
$$

For $h>0$ define $r,\lambda_\pm$ as in §664 and set

$$
\begin{gathered}
 k=M(a\lambda_+,b\lambda_-)+M(a\lambda_-,b\lambda_+),\quad
 \kappa=\frac{h^2(\mu-k)}{r^2\mu^2}>0,\quad F_0=|0\rangle\langle0|,\\
 J=\mathcal K_{a,b}(F_0)/\mu-\begin{pmatrix}p&hc\\hd_0&0\end{pmatrix},\quad
 A_\alpha=\begin{pmatrix}h&q\\0&0\end{pmatrix},\quad
 A_\beta=\begin{pmatrix}h&0\\q&0\end{pmatrix},\\
 \Gamma_{a,b}(H)=\langle H,\mathcal K_{a,b}H\rangle
 +\frac{|\langle H,J\rangle|^2}{\kappa}
 +\frac bq|\langle H,A_\alpha\rangle|^2
 +\frac aq|\langle H,A_\beta\rangle|^2 .
\end{gathered}
\tag{667.3}
$$

For diagonal faithful $P=\operatorname{diag}(p,q)$ instead use the separate positive quadratic form

$$
 \Gamma^{(0)}_{a,b}(H)=\langle H,\mathcal K_{a,b}H\rangle
                         +bq|H_{01}|^2+aq|H_{10}|^2 .
\tag{667.4}
$$

With $\Gamma$ denoting the applicable form, the exact optimal leading physical score is

$$
 \mathsf S_{m,n}(a,b;P)
 :=\sup_{\mathcal Q>0}\frac{2\|E\|_1^2}{\mathcal Q}
 =4\max_{\substack{H:\mathbb C^2\otimes E_b\to\mathbb C^2\otimes E_a\\\|H\|\le1}}
       \sum_{i=1}^m\sum_{j=1}^n\Gamma_{a,b}(H_{ij}).
\tag{667.5}
$$

The maximum is finite and is attained by physical directions at fixed finite $m,n,P,\omega$. Spectators contribute neither loss nor residual.

Proof. First check the constraints in §660 rather than introducing independent abstract links. Each retained entry of $D$ has only environmental cross entries, so $\operatorname{Tr}_E D=0$; likewise $\operatorname{Tr}U=\operatorname{Tr}V=\operatorname{Tr}W=0$. Thus the actual marginals are exactly $P,Q_\tau$, and the states have trace one. Put $B_1=\bigl(\begin{smallmatrix}U&W\\W^*&V\end{smallmatrix}\bigr)$. The bounds

$$
 P\otimes\omega+tD\ \ge\bigl(\lambda_{\min}(P\otimes\omega)-|t|\|D\|\bigr)I,
 \qquad
 I_2\otimes\omega+tB_1\ \ge\bigl(\lambda_{\min}(\omega)-|t|\|B_1\|\bigr)I
$$

are positive for sufficiently small $|t|$. Congruence by $Q_\tau^{1/2}\otimes I$ preserves faithfulness for every $0<\tau<1$. This works with every fixed faithful spectator block. The ordinary return also has trace one: cyclicity gives $\operatorname{Tr}Y=\operatorname{Tr}[Q_\tau(Q_\tau^{-1/2}P Q_\tau^{-1/2})]=1$.

In the product eigenbasis of $R=P\otimes\omega$, the logarithmic derivative $L_R$ multiplies an $a$-to-$b$ entry by $1/M(a\lambda_k,b\lambda_l)$. Its reverse entry contributes the same real energy, so $\langle D,L_RD\rangle=2\sum\langle T_{ij},\mathcal F_{a,b}T_{ij}\rangle$. Also $(L_\omega U)_{e_i f_j}=u_{ij}/\mu$, and similarly for $V$. Consequently $-2\operatorname{Tr}(DA)=-4\sum\operatorname{Re}(\overline{T_{ij,00}}u_{ij}+\overline{T_{ij,11}}v_{ij})/\mu$, while the two diagonal-reference costs are $2\sum(p|u_{ij}|^2+q|v_{ij}|^2)/\mu$. Finally, the actual ordered $W$ cost is

$$
 2q\|\omega^{-1/2}W\|_2^2
 =2q\sum_{i,j}\left(\frac{|W_{e_i f_j}|^2}{a}+\frac{|W_{f_j e_i}|^2}{b}\right)
 =2q\sum_{i,j}\left(\frac{|\alpha_{ij}|^2}{b}+\frac{|\beta_{ij}|^2}{a}\right).
$$

These are precisely $\mathcal Q=2\sum\mathcal E_{ij}$, with no cross terms between distinct links, even when they share an endpoint.

For the residual, the Sylvester derivative in §660 has $(S_\omega U)_{e_i f_j}=u_{ij}/(\sqrt a+\sqrt b)$. Hence the oriented retained matrix of $L_1$ is

$$
 (L_1)_{e_i f_j}=\begin{pmatrix}
 u_{ij}/(\sqrt a+\sqrt b)&a^{-1/2}W_{e_i f_j}\\
 0&v_{ij}/(\sqrt a+\sqrt b)
 \end{pmatrix}.
$$

Multiplication by $P\otimes\sqrt\omega$ on the right supplies the factor $\sqrt b$; the adjoint reverse term multiplied on the left supplies $\sqrt a$. Their sum is exactly $R_1$ in (667.1), including both independent $W$ entries. All derivatives preserve the environmental cross support, which proves the displayed block form of $E$. A singular-value decomposition of $F$ gives eigenvalues $\pm s_l(F)$ and possible zeros for this Hermitian matrix, proving the nuclear-norm factor two in (667.2).

For $h>0$, the square completion in §664 is entrywise valid at these unnormalized $a,b$: $\mathcal K_{a,b}(I)=\mu P$, and the same logarithmic-mean integral gives $k<\mu$. For each link put $Z=T-\mathcal K_{a,b}(\operatorname{diag}(u,v))/\mu$ and $s_0=u-v$. Direct substitution into (667.1) gives

$$
 \mathcal E=\langle Z,\mathcal F_{a,b}Z\rangle+\kappa|s_0|^2
                 +q(|\alpha|^2/b+|\beta|^2/a),\qquad
 F_{ij}=Z+Js_0-A_\alpha\alpha-A_\beta\beta.
\tag{667.6}
$$

The common $u=v$ direction is the entire quadratic kernel and has zero residual. At $h=0$, $\mathcal K_{a,b}(F_0)=\mu p F_0$ and $J=0$ as in §665. Both $u,v$ directions disappear after square completion, leaving $\mathcal E=\langle Z,\mathcal F_{a,b}Z\rangle+q(|\alpha|^2/b+|\beta|^2/a)$ and $F_{ij}=Z-qe_{01}\alpha-qe_{10}\beta$. Its dual is exactly (667.4), without dividing by $\kappa=0$. In either case every quadratic kernel has zero residual.

Nuclear duality uses one shared rectangular contraction $H$, with pairing $\operatorname{Re}\operatorname{Tr}(H^*F)=\sum_{ij}\operatorname{Re}\langle H_{ij},F_{ij}\rangle$. The squared support functional of each completed link energy is (667.3), or (667.4). Cauchy–Schwarz in the direct sum of all completed energy spaces therefore gives

$$
 \left|\operatorname{Re}\operatorname{Tr}(H^*F)\right|^2
 \le\left(\sum_{ij}\mathcal E_{ij}\right)
       \left(\sum_{ij}\Gamma_{a,b}(H_{ij})\right).
\tag{667.7}
$$

This support value is exact. For example at $h>0$ its Riesz directions are $Z_{ij}=\mathcal K_{a,b}H_{ij}$, $s_{0,ij}=\langle J,H_{ij}\rangle/\kappa$, $\alpha_{ij}=-(b/q)\langle A_\alpha,H_{ij}\rangle$ and $\beta_{ij}=-(a/q)\langle A_\beta,H_{ij}\rangle$. Choose $u_{ij}=s_{0,ij},v_{ij}=0$ and recover $T_{ij}$ from $Z_{ij}$. The same construction omitting $s_0$ works at $h=0$. Thus all link optima can be realized simultaneously with equality in the direct-sum inequality; there is no independent choice of singular bases in the norm dual. Taking the maximum over the compact contraction ball, and using the Riesz directions of a maximizing $H$, gives

$$
 \sup\frac{\|F\|_*^2}{\sum\mathcal E_{ij}}
 =\max_{\|H\|\le1}\sum\Gamma_{a,b}(H_{ij}).
$$

The score in Lemma 660.1 equals $2(2\|F\|_*)^2/(2\sum\mathcal E_{ij})$, proving the squared-dual factor four in (667.5). All these directions are finite and obey the already checked physical constraints. Lemma 660.1 then realizes the score as an iterated limit, or along $\tau=t^6$, since $\sqrt\tau(1+|\log\tau|)=o(|t|)$. This uses a single fixed faithful $\omega$, not a uniform interchange over changing spectral floors or maximizing directions.

## 668. Sharp equal multiplicities with arbitrary complex cross links

**Theorem 668.1 (Exact square multiplicity law).** In Theorem 667.1 let $m=n=d\ge1$. For every faithful retained qubit $P$, including diagonal $P$, the complete bipartite physical optimum satisfies

$$
 \mathsf S_{d,d}(a,b;P)
 =4d\max_{U\in U(2)}\Gamma_{a,b}(U)
 =d\,\mathsf S_{1,1}(a,b;P)
 =s\,C_{\rm pair}(\bar a,\bar b;P),
 \quad s=d(a+b),\quad \bar a=\frac a{a+b},\quad\bar b=\frac b{a+b}.
\tag{668.1}
$$

Here $C_{\rm pair}$ is the normalized value (664.1) when $h>0$. When $h=0$ it is the separate value from §665,

$$
 C_{\rm pair}(\bar a,\bar b;\operatorname{diag}(p,q))
 =4\max\{M(\bar a,\bar b),\ M(\bar a p,\bar b q)+M(\bar a q,\bar b p)+q\}.
\tag{668.2}
$$

Thus $\mathsf S_{d,d}\le sC_P$, where $C_P=6-4\det(P)/q<6$ (equal to $2+4q$ at $h=0$), strictly for $a\ne b$. At $h>0$ and $a=b$ this ceiling is attained. For diagonal $P$ the exact value is (668.2); equality in the ceiling is not asserted for every such $P$. In all cases the exact value (668.1) is physically attained in the collapsed limit on $d$ matched links, although the upper bound permits every one of the $d^2$ complex cross links.

Proof. Both (667.3) and (667.4) are positive complex quadratic forms on $M_2(\mathbb C)$. With a fixed column vectorization write $\Gamma(X)=\operatorname{vec}(X)^*G\operatorname{vec}(X)$, $G\ge0$. Then $\mathcal G(H)=\sum_{ij}\Gamma(H_{ij})$ is convex in the full square matrix $H$. Every square contraction is a convex combination of unitaries: in its singular-value decomposition, express the diagonal singular values in $[0,1]$ as the means of independent signs $\pm1$, and multiply the resulting diagonal sign unitaries by the two singular-vector unitaries. Convexity therefore reduces the maximum of $\mathcal G$ to unitary $H$.

For such $H$, put $K_{ij}=H_{ij}/\sqrt d$. The two unitary identities, summed over environmental indices, give separately

$$
 \sum_{ij}H_{ij}H_{ij}^*=dI_2,\qquad
 \sum_{ij}H_{ij}^*H_{ij}=dI_2.
$$

Consequently $\Phi(X)=\sum_{ij}K_{ij}XK_{ij}^*$ is a completely positive, unital, trace-preserving qubit map. Equivalently it is $(\operatorname{id}_2\otimes\operatorname{Tr}_E)[H(X\otimes I_d/d)H^*]$. Its unnormalized Choi matrix in the same vectorization convention is

$$
 J(\Phi)=\sum_{ij}|K_{ij}\rangle\!\rangle\langle\!\langle K_{ij}|,
 \qquad \sum_{ij}\Gamma(H_{ij})=d\operatorname{Tr}(GJ(\Phi)).
\tag{668.3}
$$

This is a linear functional of the channel's Choi matrix, independent of its Kraus representation.

For completeness, every unital trace-preserving qubit map is a convex combination of unitary conjugations. On the traceless Pauli coordinates it acts by a real $3\times3$ matrix $M$. A signed singular-value decomposition uses rotations in $SO(3)$ on both sides, allowing signs in the three diagonal entries $\lambda_1,\lambda_2,\lambda_3$. Each rotation is implemented by a qubit unitary conjugation: an axis-angle rotation lifts to $\exp(-i\theta\,\mathbf n\cdot\boldsymbol\sigma/2)$. After these two conjugations the channel is Pauli diagonal. It equals $\sum_{\mu=0}^3 p_\mu\sigma_\mu X\sigma_\mu$, where $\sigma_0=I$ and

$$
\begin{aligned}
 p_0&=(1+\lambda_1+\lambda_2+\lambda_3)/4,&
 p_1&=(1+\lambda_1-\lambda_2-\lambda_3)/4,\\
 p_2&=(1-\lambda_1+\lambda_2-\lambda_3)/4,&
 p_3&=(1-\lambda_1-\lambda_2+\lambda_3)/4.
\end{aligned}
$$

Indeed these coefficients give exactly its action on $I,\sigma_1,\sigma_2,\sigma_3$. The four orthogonal Bell vectors $|\sigma_\mu\rangle\!\rangle/\sqrt2$ diagonalize its Choi matrix with eigenvalues $2p_\mu$. Complete positivity forces $p_\mu\ge0$ and their sum is one. Undoing the conjugations proves $\Phi(X)=\sum_\mu p_\mu U_\mu XU_\mu^*$ with at most four unitaries. This proves the needed mixed-unitary statement directly.

Use this Kraus representation in (668.3). Choi linearity gives

$$
 \sum_{ij}\Gamma(H_{ij})=d\sum_\mu p_\mu\Gamma(U_\mu)
 \le d\max_{U\in U(2)}\Gamma(U).
$$

Equality holds for $H_{ij}=\delta_{ij}U$, that is $H=U\otimes I_d$ in retained-first tensor ordering, with a maximizing $U$. This proves the first two equalities of (668.1), using the physical dual (667.5), for both retained cases. For $h=0$, substitution of $U=\bigl(\begin{smallmatrix}x&y\\-\bar y&\bar x\end{smallmatrix}\bigr)$ into (667.4) gives $\mu|x|^2+(k+q(a+b))|y|^2$, where $k=M(ap,bq)+M(aq,bp)$. Normalizing $a+b$ gives exactly (668.2), including $P=I/2$ without any division by a vanished diagonal-direction cost.

The logarithmic mean and $\mathcal K_{a,b}$ scale linearly under $(a,b)\mapsto\eta(a,b)$. In (667.3), $J$ is unchanged and $\kappa$ scales by $1/\eta$, so $\Gamma$ also scales linearly; (667.4) has the same property. This proves the mass equality in (668.1). Corollary 665.2 supplies $C_{\rm pair}\le C_P$ and strictness for unequal weights at $h>0$. At $h=0$, $k\le\mu\le1/2$ for normalized weights, strictly $\mu<1/2$ when they differ, giving the same strict comparison. For actual attainment choose a scalar-pair maximizing physical direction and repeat it on $d$ matching links, with all other entries zero. Then the residual norm and quadratic cost are both multiplied by $d$, so the squared-norm-to-cost score is multiplied by $d$. The positivity and limit checks in Theorem 667.1 apply to this fixed finite family with any allowed faithful spectators. No claim of uniformity in dimension, spectral floor, or a moving sequence of optimizers is needed.

**Corollary 668.2 (Orthogonal sums of square bipartite classes).** Suppose finitely many mutually orthogonal environmental classes have equal multiplicities on each of their two sides, and the perturbations have only cross links inside individual classes. If their masses are $s_\nu$, the physical leading score is at most $(\sum_\nu s_\nu)C_P\le C_P$.

Proof. The spectral log derivative makes $\mathcal Q=\sum_\nu\mathcal Q_\nu$, with no cross-class terms, and the residual itself is an orthogonal direct sum, so $\|E\|_1=\sum_\nu\|E_\nu\|_1$. Theorem 668.1 bounds this sum by $\sum_\nu\sqrt{s_\nu C_P\mathcal Q_\nu/2}$. Direct-sum Cauchy–Schwarz gives $2\|E\|_1^2/\mathcal Q\le(\sum_\nu s_\nu)C_P$. Zero-cost classes have zero residual by Theorem 667.1.

**Proposition 668.3 (A physical nonmatching fixture already in D).** The complete bipartite family of Theorem 668.1 contains directions that no common pair bases reduce to disjoint matching links, even for $d=2$, $U=V=W=0$.

Proof. Take $a=1/6,b=1/3$, no spectators, and any faithful retained $P$ as above. On the two environmental sides define the retained diagonal cross matrices of $D$ by

$$
 X=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 Y=\begin{pmatrix}1&0\\1&0\end{pmatrix},\qquad
 T_{ij}=\begin{pmatrix}X_{ij}&0\\0&Y_{ij}\end{pmatrix}.
$$

Complete $D$ by the reverse adjoint links and set all its other entries to zero. This is Hermitian, has $\operatorname{Tr}_E D=0$, and has strictly positive cost $\langle D,L_R D\rangle$, since $D\ne0$ and $L_R$ is positive definite. The states of §660 are normalized and faithful for small $|t|$; the reference bracket here is simply $I_2\otimes\omega$. If common environmental bases realized every link of $D$ on a disjoint matching, the same left and right basis changes would make both $X$ and $Y$ diagonal (after one common permutation). Their row Gramians would therefore be simultaneously diagonalizable and commute. But

$$
 XX^*=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
 YY^*=\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad
 [XX^*,YY^*]=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\ne0.
$$

Thus there are no such common pair bases. This is an admissible physical overlapping direction, not a saturation claim; sharpness of the whole family uses the finitely many matched links in Theorem 668.1.

Source and scope of this append. The block energy, ordered square-root derivative, kernel and two retained cases are derived here from the actual formulas of §§660, 664 and 665. The supplied author proof proposed the square-channel reduction, and the completed independent GPT Pro audit approved that finite-dimensional argument conditional on the physical-source identifications; the explicit substitutions and direct-sum support calculation in §667 discharge those conditions. The qubit mixed-unitary fact is standard and is proved above; the resulting physical multiplicity theorem is a repository-derived extension, not a theorem attributed to Yang. No Lean verification is claimed.

For unequal $m,n$, (667.5) remains an exact physical rectangular dual, not a proved sharp $C_P$ bound. A rectangular singular-value sign decomposition reduces its convex objective to maximal partial isometries. For $m<n$ a coisometry gives $\sum H_{ij}H_{ij}^*=mI_2$, whereas $\sum H_{ij}^*H_{ij}=\operatorname{Tr}_{E_b}(H^*H)$ need not equal $mI_2$; the normalized qubit map is unital but need not preserve trace. For $m>n$ an isometry gives the trace-preserving identity but need not give unitality. The square mixed-unitary step consequently does not prove the rectangular sharp bound. Arbitrary multieigenvalue overlaps, within-eigenspace directions coupled to those overlaps, and the unrestricted finite-displacement ordinary Petz score remain outside this result. These are fixed-faithful-base collapsed limits, in the ordinary recovery setting of [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2); no uniform moving-base extension or resolution of the unrestricted coefficient-six question is asserted.

## 追加锚（本行以下为增补区）

## 669. Sharp one-marginal Choi bounds for large rectangles

Continue Theorem 667.1 at the fixed faithful physical data of Lemma 660.1. The environmental weights $a,b$ are the actual eigenvalues, with multiplicities $m,n$; their active mass is $ma+nb$, and faithful spectators are allowed. Write

$$
 F_{m,n}(G)=\max_{\|H\|\le1}\sum_{i=1}^m\sum_{j=1}^n\Gamma_{a,b}(H_{ij}),
 \qquad \mathsf S_{m,n}=4F_{m,n}(G),\qquad
 \gamma_U=\max_{U\in U(2)}\Gamma_{a,b}(U).
\tag{669.1}
$$

Here $H:\mathbb C^2\otimes\mathbb C^n\to\mathbb C^2\otimes\mathbb C^m$, and $H_{ij}\in M_2(\mathbb C)$ are its environmental blocks. The positive complex form $\Gamma$ is exactly (667.3), or the separate diagonal form (667.4).

Convention correction for the Choi formula (668.3): use output-first vectorization, explicitly

$$
 |X\rangle\!\rangle=\sum_{r,s=0}^1X_{rs}|r\rangle_{\rm out}\otimes|s\rangle_{\rm in}
 =(X_{00},X_{01},X_{10},X_{11})^T,\quad
 \Gamma(X)=\langle\!\langle X|G|X\rangle\!\rangle.
\tag{669.2}
$$

Thus $\operatorname{Tr}_{\rm in}|X\rangle\!\rangle\langle\!\langle X|=XX^*$ and $\operatorname{Tr}_{\rm out}|X\rangle\!\rangle\langle\!\langle X|=(X^*X)^T$. Conventional column stacking has the tensor factors reversed: it requires conjugating both $G$ and the Choi matrix by the tensor flip and exchanging the marginal labels. The earlier square argument is unchanged, since both marginals there equal the identity. All coordinates and certificates below use (669.2).

**Theorem 669.1 (Sharp large-rectangle Choi law).** Define

$$
 \gamma_L=\max_{C\ge0,\ \operatorname{Tr}_{\rm in}C=I_2}\operatorname{Tr}(GC)
 =\min_{Y=Y^*,\ Y\otimes I_2\ge G}\operatorname{Tr}Y,
 \qquad
 \gamma_R=\max_{C\ge0,\ \operatorname{Tr}_{\rm out}C=I_2}\operatorname{Tr}(GC).
\tag{669.3}
$$

For $m\le n$, $F_{m,n}\le m\gamma_L$, with equality whenever $n\ge2m$. For $m\ge n$, $F_{m,n}\le n\gamma_R$, with equality whenever $m\ge2n$. Moreover $F_{m,m}=m\gamma_U$, and for $m\le n\le2m$, putting $k_0=n-m$ gives

$$
 F_{m,n}\ge(m-k_0)\gamma_U+k_0\gamma_L.
\tag{669.4}
$$

Proof. The feasible Choi sets are compact: positivity and either marginal identity give trace two. The left primal has the strictly positive point $I_4/2$ and its dual has a strictly feasible large scalar $Y$, so finite-dimensional SDP duality gives (669.3). For $m\le n$, singular-value sign averaging expresses every $2m\times2n$ contraction as a convex combination of coisometries. Since $G\ge0$, the objective is convex, so its maximum is attained at $HH^*=I_{2m}$. Summing the diagonal environmental blocks of this identity gives

$$
 \sum_{ij}H_{ij}H_{ij}^*=mI_2,\qquad
 C_H=\frac1m\sum_{ij}|H_{ij}\rangle\!\rangle\langle\!\langle H_{ij}|,
 \qquad \operatorname{Tr}_{\rm in}C_H=I_2.
$$

This proves the upper bound. A maximizing extreme Choi matrix has rank at most two: supported Hermitian variations at rank $r$ have real dimension $r^2$, whereas the partial trace has four real coordinates. If $r^2>4$, a nonzero supported variation with zero partial trace exists. The Choi matrix is positive definite on its support, so both sufficiently small positive and negative variations remain positive, contradicting extremality. Factor an optimal rank-at-most-two matrix as $\sum_{\nu=1}^2|K_\nu\rangle\!\rangle\langle\!\langle K_\nu|$, padding by zero if needed. Then $K_1K_1^*+K_2K_2^*=I_2$. Put $K_1,K_2$ in columns $2i-1,2i$ of environmental row $i$ and zeros elsewhere. For $n\ge2m$ this is a coisometry and gives $m\gamma_L$. The transposed construction proves the right-marginal statement; its constraint implies $\sum K_\nu^*K_\nu=I_2$ by (669.2). The square identity is Theorem 668.1. Finally, take $k_0$ disjoint $1\times2$ optimal Choi rows and $m-k_0$ disjoint $1\times1$ optimal unitary rows, using exactly $n$ columns, to obtain (669.4). Every maximizing contraction has the physical Riesz realization of Theorem 667.1, with positive energy and faithful small-$t$ states along $\tau=t^6$.

## 670. A fixed faithful physical separation from disjoint matching

**Proposition 670.1 (Explicit noncentral matching separation).** Let

$$
 a=\frac14,\quad b=\frac15,\quad m=1,\quad n=2,\quad
 \omega=\operatorname{diag}\left(\frac14,\frac15,\frac15,\frac7{20}\right),
 \quad P=\begin{pmatrix}181/200&9\sqrt{19}/200\\9\sqrt{19}/200&19/200\end{pmatrix}.
\tag{670.1}
$$

For perturbations between the $a$- and $b$-eigenspaces, leaving the spectator untouched, $\mathsf S_{1,2}>237/125$, whereas the supremum on every disjoint matching between those same spaces is $<9/5$. Their strict physical score gap is $>12/125$.

Proof. Put $\epsilon=1/20$, $r=1-2\epsilon=9/10$, and

$$
 R_\epsilon=\begin{pmatrix}\sqrt{1-\epsilon}&-\sqrt\epsilon\\\sqrt\epsilon&\sqrt{1-\epsilon}\end{pmatrix},
 \quad P=R_\epsilon\operatorname{diag}(1-\epsilon,\epsilon)R_\epsilon^T,
 \quad q=\frac{19}{200},\quad \frac{h^2}{q}=\frac{81}{200},\quad h<\frac15.
$$

Use the coisometry $H=[E_{00}\ E_{10}]$ in the retained collapse basis. Set $\ell=M(a,b)$, $k_1=M(a(1-\epsilon),b\epsilon)$, $k_2=M(a\epsilon,b(1-\epsilon))$. The $\mathcal K$ contributions sum, by rotating the two matrix units, to $\ell((1-\epsilon)^2+\epsilon^2)+k_1\epsilon+k_2(1-\epsilon)$. The two independent $W$ terms sum to $(a+b)h^2/q+aq$, and the $J$ term is nonnegative. Hence

$$
 F_{1,2}\ge\Gamma(E_{00})+\Gamma(E_{10})
 \ge\ell\frac{181}{200}+\frac{k_1}{20}+\frac{19k_2}{20}
       +\frac9{20}\frac{81}{200}+\frac14\frac{19}{200}.
\tag{670.2}
$$

Here is a wholly rational logarithmic certificate. For $x>1$, $z=(x-1)/(x+1)$ and $N=96$, use

$$
 L_N(x)=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1},\qquad
 L_N(x)<\log x<L_N(x)+\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\tag{670.3}
$$

Dividing $u-v$ by these bounds for $x=u/v$, with $u>v$, gives

$$
 \frac{224}{1000}<\ell<\frac{225}{1000},\qquad
 \frac{71}{1000}<k_1<\frac{72}{1000},\qquad
 \frac{65}{1000}<k_2<\frac{66}{1000},\qquad
 \frac{55}{1000}<\zeta=\frac{\sqrt a-\sqrt b}{\sqrt a+\sqrt b}<\frac{57}{1000}.
\tag{670.4}
$$

The last comparison follows by squaring $(1+\zeta)/(1-\zeta)$ against $a/b=5/4$. With $k=k_1+k_2$ and $g=k+(\ell r\zeta-k_1+k_2)^2/(\ell-k)$, the displayed bounds give

$$
 \ell-k>\frac{86}{1000},\quad
 0<\frac{4088}{10^6}<\ell r\zeta-k_1+k_2<\frac{65425}{10^7},\quad
 g<\frac{138}{1000}+\frac{(65425/10^7)^2}{86/1000}<\frac{139}{1000}.
$$

The unnormalized two branches of Theorem 664.1 therefore obey

$$
 \gamma_U=\max\left\{\ell+(a+b)(q+h^2/q),\
 \lambda_{\max}\begin{pmatrix}\ell+(a+b)h^2/q&h(b-a)\\h(b-a)&(a+b)q+g\end{pmatrix}\right\}<\frac9{20}.
\tag{670.5}
$$

Indeed the first branch is $\ell+9/40<9/20$. The second is at most its largest diagonal plus $h|b-a|$, hence $<1669/4000<9/20$. The lower bounds in (670.4) make (670.2) strictly greater than $23701/50000>237/500$. Multiply by four. A matching between a one-dimensional and a two-dimensional eigenspace has at most one link, whose basis-independent optimum is $4\gamma_U$. The Riesz direction for this $H$ has positive loss, and (667.7) makes its physical score at least $4\sum\Gamma(H_{ij})$; Theorem 667.1 checks all marginal and positivity constraints. Thus these are actual faithful fixed-data directions. The comparison uses the same $a,b$ on both sides, including the unused faithful spectator, and is a separation from matching rather than a violation of the $C_P$ ceiling.

For the equal-weight mechanism behind this fixture, put $a=b=A>0$ and keep $P_\epsilon$ above. If $X'=R_\epsilon^TXR_\epsilon$ and $\lambda=M(1-\epsilon,\epsilon)$, the $\mathcal K,J$ part satisfies exactly

$$
 \frac{\Gamma_0(X)}A=(1-\epsilon)|X'_{++}|^2+\epsilon|X'_{--}|^2
 +\lambda(|X'_{+-}|^2+|X'_{-+}|^2)
 +\frac{1-2\lambda}{4}|X'_{+-}+X'_{-+}|^2.
$$

Summing at $E_{00},E_{10}$ gives $A(5/4-q+\lambda/2)$. Adding the $W$ terms and subtracting $\gamma_U=A+2A(q+h^2/q)$ leaves $A(1/4-2q+\lambda/2)$. At $\epsilon=1/20$ this exceeds $3A/50$. The noncentral rational certificate above supplies distinct fixed environmental eigenvalues directly.

## 671. Every diagonal rectangle and an all-support diagonal bound

**Theorem 671.1 (Integral transportation formula).** Let $P=\operatorname{diag}(p,q)>0$, $p+q=1$. For actual $a,b>0$, set

$$
 \ell=M(a,b),\quad
 w_{00}=p\ell,\quad w_{01}=M(ap,bq)+bq,\quad
 w_{10}=M(aq,bp)+aq,\quad w_{11}=q\ell.
\tag{671.1}
$$

If $m\le n$, put $k_0=\min(n-m,m)$, $\alpha=w_{01}-w_{00}$, $\beta=w_{10}-w_{11}$. The exact physical score is $4F_{m,n}$, where

$$
 \begin{aligned}
 F_{m,n}=m(w_{00}+w_{11})+\max\{&0,\ m(\alpha+\beta),\ k_0\alpha,\ k_0\beta,\\
 &(m-k_0)\alpha+m\beta,\ m\alpha+(m-k_0)\beta\}.
 \end{aligned}
\tag{671.2}
$$

For $m>n$, transpose the coefficient array and exchange $m,n$; equivalently exchange $(m,a)$ with $(n,b)$. This is a separate diagonal theorem, including $P=I_2/2$, with no $J^2/\kappa$ quotient.

Proof. Square completion in (667.4) gives $\Gamma(X)=\sum_{r,s}w_{rs}|X_{rs}|^2$. For a coisometry let $x_{rs}=\sum_{ij}|(H_{ij})_{rs}|^2$. Its two row sums equal $m$ and its two column sums are at most $n$. The resulting two-color transportation polytope is an upper relaxation of the contraction problem. Writing $x=x_{01}$ and $y=x_{10}$ gives

$$
 0\le x,y\le m,\quad |x-y|\le n-m,\qquad
 \sum w_{rs}x_{rs}=m(w_{00}+w_{11})+\alpha x+\beta y.
$$

Its vertices are $(0,0),(m,m),(k_0,0),(0,k_0),(m-k_0,m),(m,m-k_0)$, with repetitions allowed when $k_0=0$ or $m$. They are integral, proving integrality here directly. Every integral feasible mass table is realized: label the $m$ scalar rows of each retained color by their destination column color, with the prescribed counts, and assign distinct column labels within each destination color. Each such color has $n$ columns and receives at most $n$ rows. Put one entry $1$ in each assigned row and zeros elsewhere. This coordinate coisometry has exactly the specified masses. Thus the relaxation is sharp, and the six vertex values are (671.2). Equivalently, integral bipartite transportation realizes the optimum. At $m=n$ the answer is $m\max\{\ell,M(ap,bq)+M(aq,bp)+q(a+b)\}$; at $n\ge2m$ it is $m[\max(w_{00},w_{01})+\max(w_{10},w_{11})]$. Physical realization follows from the diagonal completion with $u=v=0$, $Z=\mathcal K H$ and the two $W$ Riesz variables from §667; the absent $s_0/\kappa$ equation is omitted.

**Theorem 671.2 (All-support diagonal retained bound).** For faithful diagonal retained $P=\operatorname{diag}(p,q)$ and any finite faithful environmental state $\omega$, every admissible direction of Lemma 660.1, allowing all environmental entries, satisfies

$$
 \frac{2\|E\|_1^2}{\mathcal Q}\le2+4q=C_P\qquad(\mathcal Q>0).
\tag{671.3}
$$

Proof. Put $R=P\otimes\omega$, $A=\operatorname{diag}(L_\omega U,L_\omega V)$, $Z=D-\operatorname{diag}(pU,qV)$ and $Y=\omega^{-1/2}W$. In a common eigenbasis, $K_R(A)=\operatorname{diag}(pU,qV)$, so the source-reference completion cancels exactly, and

$$
 \mathcal Q=\langle Z,L_RZ\rangle+2q\|Y\|_2^2,\qquad
 E=Z-q\begin{pmatrix}0&Y\sqrt\omega\\\sqrt\omega Y^*&0\end{pmatrix}.
\tag{671.4}
$$

The identity in the first assertion follows entrywise from $M(p\omega_i,p\omega_j)=pM(\omega_i,\omega_j)$ and the analogous $q$ identity; also $\langle A,K_RA\rangle$ equals the reference quadratic cost. Pair (671.4) with a Hermitian contraction $H$. The squared dual energy norm, after dropping constraints only to enlarge it, is

$$
 \langle H,K_RH\rangle+2q\|H_{01}\sqrt\omega\|_2^2
 \le\operatorname{Tr}(RH^2)+2q\operatorname{Tr}\omega\le1+2q.
$$

Here $M(s,t)\le(s+t)/2$ bounds the first term in the $R$ eigenbasis, $H^2\le I$, and $H_{01}$ is a contraction. Hermitian trace-norm duality gives (671.3). No spectral partition or disjoint-support assumption was used, and no sharpness at each fixed $\omega$ is asserted.

## 672. An exact coherent rectangular value with isolated certificates

Fix $P_0=\bigl(\begin{smallmatrix}1/2&3/10\\3/10&1/2\end{smallmatrix}\bigr)$ and first compute $\Gamma$ at $a_0=1/5,b_0=4/5$. These are template weights; normalization for multiplicities will be imposed below. Put

$$
 \begin{gathered}
 L=\log4,\quad \ell=\frac3{5L},\quad k=\frac4{25}+\frac3{10L},\quad
 e=\frac9{50L}-\frac4{25},\quad g=k+\frac{e^2}{\ell-k},\\
 d_0=\ell/2+9/50,\quad d_3=\ell/2,\quad
 d_1=(\ell+g)/4+2/5,\quad d_2=(\ell+g)/4+1/10,\\
 A=\ell/5+6/25,\quad B=\ell/10,\quad C=\ell/10+3/50,\quad
 D=\ell/5,\quad t_0=(\ell-g)/4,\\
 G=\begin{pmatrix}d_0&A&C&0\\A&d_1&t_0&B\\C&t_0&d_2&D\\0&B&D&d_3\end{pmatrix}.
 \end{gathered}
\tag{672.1}
$$

This is the actual physical $G$ in (669.2). To reproduce its sixteen coefficients, the retained eigenvalues are $4/5,1/5$, the basis change is $R_0=2^{-1/2}\bigl(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\bigr)$, and the multiplier matrix of $\mathcal K$ in that eigenbasis is

$$
 \begin{pmatrix}4\ell/5&4/25\\3/(10L)&\ell/5\end{pmatrix}.
$$

Apply it entrywise to $R_0^TXR_0$ and conjugate back. In (667.3), $c=2/3$, $d=1/3$, $\kappa=(\ell-k)/(4\ell^2)$ and $J=\mathcal K(F_0)/\ell-\bigl(\begin{smallmatrix}1/2&1/5\\1/10&0\end{smallmatrix}\bigr)$. Add $|J\rangle\!\rangle\langle\!\langle J|/\kappa$, $(8/5)|A_\alpha\rangle\!\rangle\langle\!\langle A_\alpha|$ and $(2/5)|A_\beta\rangle\!\rangle\langle\!\langle A_\beta|$ to the matrix of $\mathcal K$, where $A_\alpha=\bigl(\begin{smallmatrix}3/10&1/2\\0&0\end{smallmatrix}\bigr)$ and $A_\beta=\bigl(\begin{smallmatrix}3/10&0\\1/2&0\end{smallmatrix}\bigr)$. The result is (672.1) identically over $\mathbb Q(L)$.

Specify $(x,z,v)$ exactly as the zero in the closed box $\mathcal B$ of radius $10^{-35}$ in each coordinate about these rational decimal centers:

$$
 \begin{aligned}
 x_c&=0.455383913095259077684771130234126234839017269913822479048059,\\
 z_c&=0.143140333506840573247157732867814773832288123626930425586244,\\
 v_c&=0.083449521637898724427630061953999632497127404829295939675603.
 \end{aligned}
$$

The explicit isolating equations over $\mathbb Q(L)$ are

$$
 \begin{aligned}
 f_1&=xz(x+d_0-d_1)-A^2z-(v-B)^2x,\\
 f_2&=xz(z+d_3-d_2)-(v-C)^2z-D^2x,\\
 f_3&=t_0xz-A(v-C)z-D(v-B)x,\qquad f_1=f_2=f_3=0.
 \end{aligned}
\tag{672.2}
$$

In particular the explicit real polynomial $\mathscr P(x,z,v)=f_1(x,z,v)^2+f_2(x,z,v)^2+f_3(x,z,v)^2$ has exactly this one real zero in $\mathcal B$. This multivariable isolating polynomial and its rational box specify the certificate without an optimization oracle.

**Theorem 672.1 (Evaluated coherent Choi optimum).** For (672.1),

$$
 \gamma_L=V_*:=x+z+\ell+9/50,\qquad
 1.211332758868788673139906267402<V_*<1.211332758868788673139906267403.
\tag{672.3}
$$

For all $n\ge2m$, the normalized faithful density with $a=1/(m+4n)$ on $E_a$ and $b=4/(m+4n)$ on $E_b$ has the exact sharp score

$$
 \mathsf S_{m,n}=\frac{20mV_*}{m+4n}.
\tag{672.4}
$$

At $m=1,n=2$, this lies strictly between $2.691850575263974829199791705338$ and $2.691850575263974829199791705339$.

Proof. The principal dual certificate is

$$
 Y=\begin{pmatrix}x+d_0&v\\v&z+d_3\end{pmatrix},\quad S=Y\otimes I_2-G,\quad
 N=\begin{pmatrix}A/x&(C-v)/x\\1&0\\0&1\\(B-v)/z&D/z\end{pmatrix}.
\tag{672.5}
$$

After permuting coordinates to $(0,3;1,2)$, the leading block of $S$ is $\operatorname{diag}(x,z)>0$. Its three zero Schur-complement entries are precisely (672.2), divided by $xz$. Hence $S\ge0$, $\operatorname{rank}S=2$ and $SN=0$.

For the principal primal certificate write $a_1=A/x$, $b_1=(C-v)/x$, $c_1=(B-v)/z$, $d'_1=D/z$ and solve the following linear system for a real symmetric $M=(s_{ij})$:

$$
 \begin{pmatrix}a_1^2+1&2a_1b_1&b_1^2\\c_1^2&2c_1d'_1&(d'_1)^2+1\\c_1&a_1+d'_1&b_1\end{pmatrix}
 \begin{pmatrix}s_{11}\\s_{12}\\s_{22}\end{pmatrix}
 =\begin{pmatrix}1\\1\\0\end{pmatrix},\qquad C_*=NMN^T.
\tag{672.6}
$$

The coefficient matrix has determinant strictly between $-2.780114862444443250475631082236$ and $-2.780114862444443250475631082235$, so is nonsingular. The exact rational enclosures are

$$
 \begin{aligned}
 0.654736195788273647104152671314&<s_{11}<0.654736195788273647104152671315,\\
 0.115176214159475496235684881088&<s_{12}<0.115176214159475496235684881089,\\
 0.723093939886284401306028837335&<s_{22}<0.723093939886284401306028837336,\\
 0.460170215090591115002207380763&<\det M<0.460170215090591115002207380764.
 \end{aligned}
\tag{672.7}
$$

Thus $M$ is positive definite by its leading principal minors; $N$ has full column rank, so $C_*\ge0$ has rank two. Equations (672.6) say exactly $\operatorname{Tr}_{\rm in}C_*=I_2$. Since $SC_*=0$,

$$
 \operatorname{Tr}(GC_*)=\operatorname{Tr}((Y\otimes I_2)C_*)=\operatorname{Tr}Y=V_*.
$$

Dual feasibility bounds every complex feasible Choi matrix by this value, proving equality. A concrete Kraus pair is obtained by reshaping the columns of $NT$, in order (669.2), where

$$
 T=\begin{pmatrix}\sqrt{s_{11}}&0\\s_{12}/\sqrt{s_{11}}&\sqrt{s_{22}-s_{12}^2/s_{11}}\end{pmatrix}.
\tag{672.8}
$$

The positive definiteness just proved makes $T$ invertible. Use these two Kraus blocks in Theorem 669.1, then the physical Riesz variables of §667. Homogeneity under $(a_0,b_0)\mapsto5(a_0,b_0)/(m+4n)$ proves (672.4).

For reproducibility, the root enclosure and (672.7) use only rational interval arithmetic, as follows. With $N_L=110$, let

$$
 l=4\sum_{j=0}^{109}\frac1{3^{2j+1}(2j+1)},\qquad
 0<L-l<\frac{4}{3^{221}\,221}\frac98.
\tag{672.9}
$$

Round interval operations outwards to multiples of $10^{-85}$. Enclose the coefficients by (672.9). Let $f=(f_1,f_2,f_3)$ and use its explicit Jacobian

$$
 J_f=\begin{pmatrix}
 z(2x+d_0-d_1)-(v-B)^2&x(x+d_0-d_1)-A^2&-2x(v-B)\\
 z(z+d_3-d_2)-D^2&x(2z+d_3-d_2)-(v-C)^2&-2z(v-C)\\
 t_0z-D(v-B)&t_0x-A(v-C)&-Az-Dx
 \end{pmatrix}.
\tag{672.10}
$$

Set $c=(x_c,z_c,v_c)$ and let $R$ be the exact rational inverse of the entrywise midpoint of the interval matrix $J_f(c)$. Direct interval multiplication verifies

$$
 c-Rf(c)+(I-RJ_f(\mathcal B))(\mathcal B-c)\subset\operatorname{int}\mathcal B,
 \qquad\|I-RJ_f(\mathcal B)\|_\infty<4\cdot10^{-34}.
\tag{672.11}
$$

In fact the first interval in (672.11) lies within $4\cdot10^{-61}$ of $c$ in infinity norm. For the actual $L$, the map $u\mapsto u-Rf(u)$ maps the box into itself and is a strict contraction there. Its unique fixed point proves existence and uniqueness of the zero, including $x,z>0$. Interval inversion of (672.6), by cofactors and determinant, verifies nonsingularity and (672.7). This supplies both the isolation proof and a finite exact arithmetic replay; no numerical SDP solver or root solve is part of verification.

For comparison, the same arithmetic applied to the two principal minors proves

$$
 \gamma_U=\ell+17/25,\qquad
 (\ell+17/25)I_2-\begin{pmatrix}\ell+9/50&9/50\\9/50&1/2+g\end{pmatrix}>0,
 \qquad V_*-\gamma_U>0.098524246602099650931928863101.
\tag{672.12}
$$

The displayed matrix is the real branch; its slack has first principal minor $1/2$ and determinant strictly between $0.077740045248017506813610045262$ and $0.077740045248017506813610045263$. The imaginary branch is $\ell+17/25$. In particular $\gamma_U$ lies strictly between $1.112808512266689022207977404300$ and $1.112808512266689022207977404301$. At normalized $m=1,n=2$, repeating the single-pair law would predict only $20\gamma_U/9$, between $2.472907805037086716017727565112$ and $2.472907805037086716017727565113$. This is strictly smaller than (672.4), at the same physical weights. Both remain below $C_{P_0}=118/25$.

## 673. A strict coherent obstruction below the Choi threshold

**Theorem 673.1 (Strict intermediate-dimension obstruction).** For the template matrix (672.1), every $m\le n<2m$ satisfies $F_{m,n}<mV_*$. Consequently the normalized physical score at $a=1/(m+4n),b=4/(m+4n)$ is strictly less than $20mV_* /(m+4n)$. The lower bound (669.4) remains valid. For instance at $m=2,n=3$,

$$
 3.320201815907825279068405245290<\mathsf S_{2,3}
 <3.460950739625110494685446478293.
\tag{673.1}
$$

Proof. Reshape the two columns of $N$ as

$$
 E_1=\begin{pmatrix}a_1&1\\0&c_1\end{pmatrix},\qquad
 E_2=\begin{pmatrix}b_1&0\\1&d'_1\end{pmatrix}.
$$

Using (672.9)–(672.11), the determinant with four columns $|E_1E_1^*\rangle\!\rangle$, $|E_1E_2^*\rangle\!\rangle$, $|E_2E_1^*\rangle\!\rangle$, $|E_2E_2^*\rangle\!\rangle$ obeys

$$
 3.674883950435737179875178813369<\det\mathcal D
 <3.674883950435737179875178813370.
\tag{673.2}
$$

Thus these four products are linearly independent over $\mathbb C$. Every optimal Choi matrix $C$ has $\operatorname{Tr}(SC)=0$, hence its range is contained in $\ker S=\operatorname{ran}N$: positivity gives $S^{1/2}CS^{1/2}=0$. Write $C=NM'N^*$. Its partial trace is $\sum_{r,s}M'_{rs}E_rE_s^*$. Independence makes this map injective, so (672.6) gives the unique complex optimum $C=C_*$. The Kraus pair $K_1,K_2$ from (672.8) spans the same space as $E_1,E_2$, and its four products are still independent: the change of product coordinates is the invertible map induced by $T$ and $\overline T$.

If $F_{m,n}=mV_*$, choose a maximizing coisometry $H$, as in Theorem 669.1. Its aggregate $C_H$ must equal $C_*$. Each summand $|H_{ij}\rangle\!\rangle\langle\!\langle H_{ij}|$ therefore has range in $\operatorname{span}\{|K_1\rangle\!\rangle,|K_2\rangle\!\rangle\}$. Write $H_{ij}=A_{ij}K_1+B_{ij}K_2$ with scalar $m\times n$ matrices $A,B$. Comparing the four independent products in each block of $HH^*=I_{2m}$, using $I_2=K_1K_1^*+K_2K_2^*$, yields

$$
 AA^*=BB^*=I_m,\qquad AB^*=BA^*=0.
\tag{673.3}
$$

The $2m$ rows of $\bigl(\begin{smallmatrix}A\\B\end{smallmatrix}\bigr)$ would be orthonormal in $\mathbb C^n$, forcing $n\ge2m$. This contradicts the hypothesis. The contraction ball is compact and its continuous objective attains its maximum; hence nonattainment of $mV_*$ proves a strict inequality. For (673.1), combine one unitary row and one Choi row to get the lower value $10(\gamma_U+V_*)/7$, while the strictly unattainable upper value is $20V_*/7$, and use their rational enclosures. This argument does not evaluate the coherent intermediate optimum or assert optimality of the block-sum lower bound.

## 674. Provenance and scope of the rectangular append

The large-rectangle, matching, transportation and all-support diagonal arguments integrate the supplied owner proof. The explicit coherent optimum, source identity and intermediate obstruction integrate the independently derived research proof and its exact replays. The owner proof's general Choi and matching argument received an independent GPT Pro audit; the coherent claims here rest on the displayed source identity, exact isolation, primal/dual feasibility and independence certificates. These are repository-derived extensions of §§660, 664–668, in the ordinary Petz setting of [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2), rather than results attributed to that paper. The three retained replays are `matching_rational_replay.py`, `source_identity_replay.py` and `certificate_replay.py`; their arithmetic is specified in (670.3)–(670.5) and (672.1)–(673.2).

All physical realizations use the ordered square-root derivative, independent reverse $W$ links, squared-dual factor four and exact marginals already proved in Theorem 667.1. They concern the fixed-faithful-base iterated limit or its qualified joint limit, including $\tau=t^6$. The new diagonal all-support bound is also a leading-score statement. The append establishes neither a uniform moving-spectral-floor extension nor an unrestricted finite-displacement coefficient-six theorem. General coherent intermediate optima and arbitrary coherent multieigenvalue overlaps remain outstanding. No Lean formalization or kernel verification is claimed.

## 追加锚（本行以下为增补区）

## 675. A finite rational certificate for bounded spectral contrast

**Lemma 675.1 (Logarithmic-mean determinant inequality).** For $a,b>0$ with $\max(a,b)/\min(a,b)\le3$, put
$$
 \mu=M(a,b),\qquad A=(a+b)/2,\qquad t_0=(a-b)/2,
 \qquad \zeta=\frac{\sqrt a-\sqrt b}{\sqrt a+\sqrt b}.
$$
Then, including $a=b$,
$$
 (A-\mu)\frac{2ab}{a+b}\ \ge\ (t_0-\mu\zeta)^2.
\tag{675.1}
$$

Proof. Homogeneity and interchange of $a,b$ reduce to $a+b=1$ and $x=a-b\in[0,1/2]$. Equality holds at $x=0$. Otherwise set
$$
 m=2\mu=\frac{x}{\operatorname{atanh}x},\quad
 y=\sqrt{1-x^2},\quad d=1-m,\quad w=x^2=1-y^2.
$$
Here $\zeta=x/(1+y)$, so (675.1) is $dy^2\ge(x-m\zeta)^2$. The positive series for $\operatorname{atanh}x/x$ and its geometric upper bound give
$$
 d\ge d_0:=\frac{w(5+3w)}{15+5w+3w^2},\qquad
 d\le w<y,
$$
using $\operatorname{atanh}x/x\ge1+w/3+w^2/5$ and $\operatorname{atanh}x/x\le(1-w)^{-1}$. Since $d/(d+y)^2$ increases for $0\le d<y$ and $x-m\zeta=x(d+y)/(1+y)$, it suffices to prove the desired inequality at $d_0$. With $N=5+3w$ and $B=15+5w+3w^2$, this is exactly
$$
 \begin{aligned}
 P_0(y)&=(1+y)^2y^2NB-(yB+wN)^2\\
 &=-64-368y-169y^2+1050y^3+364y^4-742y^5\\
 &\hspace{12mm}-293y^6+246y^7+105y^8-36y^9-18y^{10}\ \ge0.
 \end{aligned}
\tag{675.2}
$$

For completeness the following finite rational Bernstein certificate proves this on $[433/500,1]$, which contains $[\sqrt3/2,1]$. If $P_0(433/500+(67/500)z)=\sum_{j=0}^{10}c_jz^j$, its degree-ten Bernstein coefficients are
$$
 \beta_k=\sum_{j=0}^k c_j\frac{\binom{k}{j}}{\binom{10}{j}},\qquad
 P_0(433/500+(67/500)z)
 =\sum_{k=0}^{10}\beta_k\binom{10}{k}z^k(1-z)^{10-k}.
\tag{675.3}
$$
Exact arithmetic gives $\lfloor100\beta_k\rfloor$, in increasing $k$, equal to
$$
 (117,902,1685,2461,3230,3987,4729,5455,6160,6843,7500).
$$
Thus every $\beta_k>1$. The entire certificate is reproduced by this rational calculation (the supplied `petz-contrast-replay.py` also checks all eleven strict inequalities):

```python
from fractions import Fraction
from math import comb

coefficients = [-64, -368, -169, 1050, 364, -742,
                -293, 246, 105, -36, -18]
left = Fraction(433, 500)
width = 1 - left
assert left**2 < Fraction(3, 4)
c = [sum(Fraction(a) * comb(i, j) * left**(i-j) * width**j
         for i, a in enumerate(coefficients) if i >= j)
     for j in range(11)]
beta = [sum(c[j] * Fraction(comb(k, j), comb(10, j))
            for j in range(k+1)) for k in range(11)]
assert [100*v.numerator // v.denominator for v in beta] == [
    117, 902, 1685, 2461, 3230, 3987, 4729, 5455, 6160, 6843, 7500]
assert all(v > 1 for v in beta)
assert sum(coefficients) == 75
```

The Bernstein basis is nonnegative and sums to one on $[0,1]$. This proves (675.2), hence (675.1), strictly when $a\ne b$. No division by the vanishing $x=0$ factor is used at equality.

## 676. A common potential for every complex retained block

Keep the coherent retained state $P=\left(\begin{smallmatrix}p&h\\h&q\end{smallmatrix}\right)>0$, $p+q=1$, $h>0$, and write
$$
 r=\sqrt{(p-q)^2+4h^2}\in(0,1),\quad \lambda_\pm=(1\pm r)/2,
 \quad L=h^2/q,\quad \varepsilon=\max\{0,r^2/2-L\},\quad w_P=Pe_1.
$$
For each unnormalized positive environmental pair $a,b$, use the exact maps $\mathcal K_{a,b},\mathcal F_{a,b}$ and matrices $J,A_\alpha,A_\beta$ of (667.3). In particular, with $c=\sqrt b/(\sqrt a+\sqrt b)$ and $F_0=e_0e_0^*$,
$$
 \begin{gathered}
 k_1=M(a\lambda_+,b\lambda_-),\quad k_2=M(a\lambda_-,b\lambda_+),\quad
 k=k_1+k_2,\quad \delta=k_1-k_2,\\
 \kappa=\frac{h^2(\mu-k)}{r^2\mu^2}>0,\qquad
 J=\mathcal K_{a,b}(F_0)/\mu-
       \begin{pmatrix}p&hc\\h(1-c)&0\end{pmatrix},\\
 A_\alpha=e_0w_P^*,\qquad A_\beta=w_Pe_0^*,\qquad
 g=k+\frac{(\mu r\zeta-\delta)^2}{\mu-k}.
 \end{gathered}
$$
Thus the square completion remains exactly
$$
 \begin{aligned}
 Z&=T-\mathcal K_{a,b}(\operatorname{diag}(u,v))/\mu,\qquad s=u-v,\\
 \mathcal E&=\langle Z,\mathcal F_{a,b}Z\rangle+\kappa|s|^2
                         +q(|\alpha|^2/b+|\beta|^2/a),\\
 F&=Z+Js-A_\alpha\alpha-A_\beta\beta,\\
 \Gamma_{a,b}(H)&=\langle H,\mathcal K_{a,b}H\rangle
       +|\langle H,J\rangle|^2/\kappa
       +\frac bq|e_0^*Hw_P|^2+\frac aq|w_P^*He_0|^2.
 \end{aligned}
\tag{676.1}
$$
Pairings here are complex Hilbert–Schmidt pairings; their real parts give the real support functional. All complex variables of an off-diagonal environmental link are independent, including the two reverse $W$ variables specified in §667.

**Lemma 676.1 (Complex block potential).** If $\max(a,b)/\min(a,b)\le3$, the single positive matrix
$$
 X=P/2+w_Pw_P^*/q+(\varepsilon/2)I_2
$$
satisfies, for every $H\in M_2(\mathbb C)$,
$$
 \Gamma_{a,b}(H)\le a\operatorname{Tr}(XHH^*)+
                             b\operatorname{Tr}(XH^*H).
\tag{676.2}
$$

Proof. Choose real retained eigenvectors. In this basis $J$ has zero diagonal and off-diagonal entries
$$
 \frac{(F_0)_{+-}}\mu\bigl(k_1-\mu(1+r\zeta)/2\bigr),\qquad
 \frac{(F_0)_{+-}}\mu\bigl(k_2-\mu(1-r\zeta)/2\bigr),
 \qquad |(F_0)_{+-}|^2=h^2/r^2.
$$
For the independent complex coordinates $S=(H_{+-}+H_{-+})/\sqrt2$ and $A_0=(H_{+-}-H_{-+})/\sqrt2$, the first two terms of $\Gamma$ have diagonal-coordinate contribution $\mu\sum_i\lambda_i|H_{ii}|^2$ and off-diagonal matrix
$$
 \frac12\begin{pmatrix}k&\delta\\\delta&k\end{pmatrix}
 +\frac12\begin{pmatrix}\mu-k&e\\e&e^2/(\mu-k)\end{pmatrix}
 =\frac12\begin{pmatrix}\mu&\mu r\zeta\\\mu r\zeta&g\end{pmatrix},
 \qquad e=\mu r\zeta-\delta.
\tag{676.3}
$$
This unitary change of coordinates imposes no Hermiticity on $H$.

Subtracting the two $W$ terms in (676.1) from the $w_Pw_P^*/q$ contribution of the potential leaves
$$
 \begin{aligned}
 \frac{b|e_1^*Hw_P|^2+a|w_P^*He_1|^2}{q}
 &\ge\frac{ab}{q(a+b)}|e_1^*(HP-PH)e_1|^2\\
 &=\frac{2abL}{a+b}|A_0|^2.
 \end{aligned}
\tag{676.4}
$$
The inequality is the weighted square identity
$b|u|^2+a|v|^2-ab|u-v|^2/(a+b)=|bu+av|^2/(a+b)$. The last equality uses the product of the two real $e_1$ eigenbasis coordinates, of magnitude $h/r$.

The $P/2$ potential contributes $A\lambda_i$ on each retained diagonal coordinate and $\frac12\left(\begin{smallmatrix}A&t_0r\\t_0r&A\end{smallmatrix}\right)$ on $(S,A_0)$. Consequently twice the remaining off-diagonal deficit is bounded below by the matrix
$$
 \begin{pmatrix}
 A-\mu+(a+b)\varepsilon&r(t_0-\mu\zeta)\\
 r(t_0-\mu\zeta)&A-g+\dfrac{4abL}{a+b}+(a+b)\varepsilon
 \end{pmatrix}.
\tag{676.5}
$$
In particular the square slack in (676.4) has coefficient $2abL/(a+b)$; the entry in (676.5) is $4abL/(a+b)$ because this matrix doubles the quadratic deficit.

By the homogeneous form of Lemma 665.1, $g\le A$, including $a=b$. Moreover
$$
 \frac{4abL}{a+b}+(a+b)\varepsilon
 \ge\frac{2ab}{a+b}r^2.
\tag{676.6}
$$
For $\varepsilon=0$ this follows from $L\ge r^2/2$; otherwise use $L+\varepsilon=r^2/2$ and $a+b\ge4ab/(a+b)$. Both diagonal entries in (676.5) are nonnegative, and their product is at least
$r^2(A-\mu)2ab/(a+b)\ge r^2(t_0-\mu\zeta)^2$ by Lemma 675.1. Thus (676.5) is positive semidefinite, also when $a=b$, without dividing by $A-\mu$. The retained diagonal-coordinate deficits are $(A-\mu)\lambda_i+(a+b)\varepsilon/2\ge0$. This proves (676.2).

## 677. All-support physical score, retained sharpness and scope

**Theorem 677.1 (Bounded-contrast all-support bound).** Let $\omega>0$ be any finite-dimensional density with $\lambda_{\max}(\omega)/\lambda_{\min}(\omega)\le3$. Keep the actual states of Lemma 660.1 and its ordered triangular square-root derivative, with arbitrary Hermitian $D,U,V$ and arbitrary $W$, subject to
$$
 \operatorname{Tr}_E D=0,\qquad
 \operatorname{Tr}U=\operatorname{Tr}V=\operatorname{Tr}W=0.
$$
Allow every environmental matrix entry. For coherent faithful $P$ as in §676, the exact physical forms $\mathcal Q,E$ of Lemma 660.1 satisfy
$$
 \frac{2\|E\|_1^2}{\mathcal Q}
 \le C_P+4\varepsilon,\qquad
 C_P=2+4q+4L=6-4\det(P)/q,\qquad \mathcal Q>0.
\tag{677.1}
$$

Proof, including all pair multiplicities and diagonal entries. Diagonalize $\omega$ with eigenvalues $a_i>0$, retaining separate indices even for repeated eigenvalues. For each $i<j$ take $T=D_{ij}$, $u=U_{ij}$, $v=V_{ij}$,
$\alpha=\sqrt{a_j/a_i}\,W_{ij}$ and $\beta=\sqrt{a_i/a_j}\,\overline{W_{ji}}$. Equations (667.1) and (676.1) give its cost $2\mathcal E_{ij}$ and residual blocks $F_{ij},F_{ij}^*$. For $i=j$ instead take
$$
 T=D_{ii}=T^*,\quad u=U_{ii}\in\mathbb R,\quad v=V_{ii}\in\mathbb R,
 \quad \alpha=W_{ii},\quad\beta=\overline{W_{ii}},\quad a=b=a_i.
$$
Direct substitution into Lemma 660.1 gives the single-block cost $\mathcal E_{ii}$, with no factor two, and Hermitian residual $F_{ii}$. In particular its $W$ cost is $2q|W_{ii}|^2/a_i$, exactly the restricted term $q(|\alpha|^2+|\beta|^2)/a_i$ in (676.1). The same square completion holds on this real subspace: $Z$ is Hermitian and $s$ is real. Hence
$$
 \mathcal Q=2\sum_{i<j}\mathcal E_{ij}+\sum_i\mathcal E_{ii}.
\tag{677.2}
$$
The exact marginal constraints can couple these diagonal blocks; enlarging the support problem by dropping those constraints gives an upper bound and requires no individual diagonal block to have zero trace.

Now use one Hermitian contraction $\mathsf H$ on the full retained-environment space, with blocks $H_{ij}$ and $H_{ji}=H_{ij}^*$. Its pairing with $E$ is
$2\sum_{i<j}\operatorname{Re}\langle H_{ij},F_{ij}\rangle+\sum_i\operatorname{Re}\langle H_{ii},F_{ii}\rangle$. For $i<j$, (667.6)–(667.7) bound the squared support divided by the pair cost by $2\Gamma_{a_i,a_j}(H_{ij})$. On a diagonal block, the unrestricted complex extension of (676.1) bounds the squared support divided by $\mathcal E_{ii}$ by $\Gamma_{a_i,a_i}(H_{ii})$. All quadratic kernels have zero residual, so zero-cost blocks cause no exception. Direct-sum Cauchy–Schwarz therefore yields
$$
 \frac{|\operatorname{Tr}(\mathsf H E)|^2}{\mathcal Q}
 \le2\sum_{i<j}\Gamma_{a_i,a_j}(H_{ij})+
                \sum_i\Gamma_{a_i,a_i}(H_{ii})
 =\sum_{i,j}\Gamma_{a_i,a_j}(H_{ij}).
\tag{677.3}
$$
The last equality follows from $\Gamma_{b,a}(H^*)=\Gamma_{a,b}(H)$: the logarithmic-mean multipliers transpose, $J_{b,a}=J_{a,b}^*$, $\kappa$ is unchanged, and $A_\alpha^*=A_\beta$. Thus each off-diagonal orientation is counted once in the ordered sum, and each diagonal index exactly once, including within repeated eigenspaces. No support partition or independent linkwise norm maximization is used.

Sum (676.2) with the same $X$ for every pair. Its right side is exactly
$$
 \operatorname{Tr}[(X\otimes\omega)\mathsf H\mathsf H^*]
 +\operatorname{Tr}[(X\otimes\omega)\mathsf H^*\mathsf H]
 \le2\operatorname{Tr}X.
\tag{677.4}
$$
Choose $\mathsf H=\operatorname{sign}(E)$. Since
$4\operatorname{Tr}X=2+4q+4L+4\varepsilon$, (677.3)–(677.4) prove (677.1). This proves the bound for overlapping links on all support in every finite dimension.

**Corollary 677.2 (Exact sharp retained class and strictness).** If $L\ge r^2/2$, the uniform bound in this environmental contrast class is exactly $C_P<6$: Corollary 665.2 attains this leading score at the tracial two-level environment $\omega=I_2/2$. This asserts sharpness over admissible environments and directions, not at each fixed $\omega$. The retained class contains every $p=q$ and every $p\ge q$ satisfying $h^2\ge q(p-q)/2$; in particular the balanced sharp value is $4+8h^2<6$. For $\varepsilon>0$, the bound is $2+4q+2r^2$, strictly below six whenever $p>r^2/2$, in particular whenever $p\ge1/2$. At $\varepsilon=0$, strictness follows from $\det(P)>0$. No sharpness of the enlarged $\varepsilon>0$ bound is asserted.

For $h=0$, apply Theorem 671.2 directly: the all-support bound is $2+4q<6$ for every finite faithful $\omega$, without any contrast assumption. There is no division by $\kappa=0$ and no coherent limiting argument in this case. A retained diagonal unitary reduces a general complex retained coherence to $h=|P_{01}|$.

These are the actual leading-score bounds of Lemma 660.1: first $\tau\downarrow0$, then $t\to0$, or the qualified joint limit $\sqrt\tau(1+|\log\tau|)=o(|t|)$ at fixed faithful data (for example $\tau=t^6$). Full trace norm, natural logarithms, exact retained marginals and independent reverse $W$ entries are retained throughout. The standard source is [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2); the present arguments integrate the supplied bounded-contrast proof as an extension of §§660–674 at source `e9313f8bc8eba08440ab251a57fcb161a2955015`, rather than attributing the new theorem to Yang. The finite rational certificate proves the stated contrast range. No claim is made for general coherent environmental contrasts, a moving spectral floor, or a global finite-displacement inequality. No Lean formalization or kernel verification is claimed.

Independent GPT Pro checked the complex block form, the weighted square estimate, the ratio-three certificate and the normalization of the assembled contraction. The ordered and diagonal link verification above uses the physical source formulas of Lemma 660.1.

## 678. Exact equality and the environmental half-mass partition

**Theorem 678.1 (Equality at a fixed environment).** Assume the sharp regime $h>0$ and $h^2/q\ge r^2/2$ of the bounded-contrast theorem. For a fixed faithful finite environment $\omega$ of dimension at least two and condition number at most three, the physical tangent attains $C_P$ if and only if there is a projection $F$ with $F\omega=\omega F$ and $\operatorname{Tr}(\omega F)=1/2$. If such a projection is absent, the optimal score is strictly below $C_P$.

On the marginal-constrained real space of physical directions the quadratic loss is nonnegative and the residual vanishes on its kernel by the completed link forms. The positive quadratic form on the quotient defines a compact unit sphere in finite dimension, so the homogenous score has a maximum. For any environment of dimension at least two, a nonzero source direction $D=I_2\otimes D_E$ with $D_E$ traceless Hermitian and $U=V=W=0$ gives positive loss.

Take an attaining direction and its Hermitian sign contraction $H$. Equality in the summed common potential bound forces $H^2=I$ because $X\otimes\omega>0$. For each pair $a\ne b$, the strict determinant comparison from the scalar contrast lemma and $M(a,b)<(a+b)/2$ give a positive definite deficit on the full retained block, so $H_{ij}=0$ there. Thus $[H,I\otimes\omega]=0$. For $a=b$, the logarithmic-mean deficit is positive on the antisymmetric coordinate because $g=k<\mu$. Equality forces symmetry on each retained block and zero values of both discarded $W$ squares. Symmetry holds in the original retained basis since the eigenbasis change is real orthogonal. The two $W$ equations then give the retained block form

$$
 H=\begin{pmatrix}B&C\\C&-hC/q\end{pmatrix},
 \qquad B=B^*,\quad C=C^*,\quad [B,\omega]=[C,\omega]=0.
$$

From $H^2=I$ we get $(1+h^2/q^2)C^2=I$ and $(B-hC/q)C=0$. The matrix $C$ is invertible, so

$$
 H=J_*\otimes S,\qquad J_*=\frac1{\sqrt{h^2+q^2}}
 \begin{pmatrix}h&q\\q&-h\end{pmatrix},\qquad
 S=S^*,\quad S^2=I,\quad[S,\omega]=0.
$$

Equality in the joint quadratic support estimate forces the completed source variable to be a nonzero real multiple of $K_R(H)$. Write $Z=D-K_R(\operatorname{diag}(L_\omega U,L_\omega V))$. In the environmental eigenbasis the diagonal block of the subtracted term at weight $a_i$ equals $K_P(\operatorname{diag}(U_{ii},V_{ii}))$ because the factors $a_i$ and $1/a_i$ cancel. The physical marginals give $\operatorname{Tr}_E Z=0$. Since $S$ commutes with $\omega$, we have $K_R(H)=K_P(J_*)\otimes\omega S$. The operator $K_P$ is invertible and $J_*\ne0$, forcing $\operatorname{Tr}(\omega S)=0$. Now $F=(I+S)/2$ has the required weight.

Conversely, assume such an $F$ exists and diagonalize $S=2F-I$ jointly with $\omega$. The test $H=J_*\otimes S$ saturates the common potential estimate and both retained-block equalities. Choose its completed Riesz representative with $V=0$. Denote by $J_{1,1}$ and $\kappa_{1,1}$ the coefficients in (667.3) evaluated at the auxiliary unnormalized weights $(1,1)$. Write $a_i$ for the environmental eigenvalues and $s_i\in\{-1,1\}$ for the corresponding signs. Set every off-diagonal environmental entry to zero, even for equal weights. On diagonal environmental entries define

$$
\begin{gathered}
 Z_{ii}=a_i s_i K_P(J_*),\qquad
 U_{ii}=a_i s_i\,\langle J_{1,1},J_*\rangle/\kappa_{1,1},\qquad
 W_{ii}=-a_i s_i\,\langle A_\alpha,J_*\rangle/q,\\
 D_{ii}=Z_{ii}+K_P\bigl(\operatorname{diag}(U_{ii},0)\bigr).
\end{gathered}
$$

These are the Riesz expressions from the completed real diagonal-link form. The inner products are real, and $A_\beta=A_\alpha^{\mathsf T}$ gives the same pairing with the real symmetric $J_*$. Thus the two oriented $W$ variables equal the real entry $W_{ii}$. Each of $U,V,D$ is Hermitian. The identity $\sum_i a_i s_i=0$ gives $\operatorname{Tr}U=\operatorname{Tr}V=\operatorname{Tr}W=0$ and $\operatorname{Tr}_E D=0$. These are all marginal constraints in Lemma 660.1. The two perturbed matrices before congruence are $P\otimes\omega+tD$ and $I_2\otimes\omega+t\bigl(\begin{smallmatrix}U&W\\W^*&V\end{smallmatrix}\bigr)$. Their bases are positive definite, so both remain positive definite for all sufficiently small $|t|$. Congruence by $Q_\tau^{1/2}\otimes I$ preserves faithfulness for $0<\tau<1$. The resulting states have marginals $P,Q_\tau$ exactly. The nonzero $Z$ has positive energy, and the joint support equality yields the claimed physical score by Lemma 660.1.

**Corollary 678.2 (Exact score attainment is NP-complete on rational spectra).** Fix $P=\bigl(\begin{smallmatrix}1/2&1/4\\1/4&1/2\end{smallmatrix}\bigr)$. The decision problem of whether the optimum in Theorem 678.1 attains $C_P$ is NP-complete on binary-encoded faithful rational environmental eigenvalue lists with condition number strictly below two.

A projection commuting with the environment splits each eigenspace in an integer rank, so a subset of the eigenvalue multiset is a certificate and its exact rational mass is computable in polynomial time. For hardness take positive integers $b_1,\ldots,b_n$ from PARTITION, write $B_0=\sum_i b_i$, and set $M=B_0+1$. Normalize the multiset with entries $M+b_i$ and $n$ copies of $M$ by its sum $2nM+B_0$. This spectrum is faithful and has ratio strictly below two. A subset of exact half mass with $k$ terms satisfies $(k-n)M=B_0/2-\sum_{i\text{ selected}}b_i$. The right side has absolute value at most $B_0/2$, forcing $k=n$ and an original partition. Any original partition fills its remaining places from the $M$ entries. The reduction has polynomial bit length and the exact equality theorem gives both implications.

## 追加锚（本行以下为增补区）

## 679. Strict half-trace potentials at spectral resonance

This append supplements §§675–678 with a certificate for arbitrary resonant rectangular multiplicities and an obstruction specific to sharing half-trace potentials for the source part $\Gamma_0$. The bounded-contrast theorem for the full $\Gamma$, and its half-mass equality criterion under the hypotheses of §678, retain their stated scope.

Keep the physical maps of (667.3) and the coherent faithful retained state

$$
 P=\begin{pmatrix}p&h\\h&q\end{pmatrix}>0,\qquad p+q=1,\quad h>0,
 \qquad x=\lambda_+>y=\lambda_->0,\quad x+y=1.
$$

A retained diagonal phase permits this choice of $h$. Matrices with a prime are in a real retained eigenbasis of $P$; potential matrices below are displayed in that basis. For unnormalized environmental weights $a,b>0$, put

$$
 \begin{gathered}
 \mu_{a,b}=M(a,b),\qquad
 k_1=M(ax,by),\quad k_2=M(ay,bx),\quad
 c=\frac{\sqrt b}{\sqrt a+\sqrt b},\quad d=1-c,\\
 F_0=|0\rangle\langle0|,\qquad
 J=\mathcal K_{a,b}(F_0)/\mu_{a,b}-cF_0P-dPF_0,\qquad
 \kappa=\frac{h^2(\mu_{a,b}-k_1-k_2)}{(x-y)^2\mu_{a,b}^2}>0,\\
 \Gamma_{a,b,0}(H)=\langle H,\mathcal K_{a,b}H\rangle
                         +\frac{|\langle H,J\rangle|^2}{\kappa}.
 \end{gathered}
\tag{679.1}
$$

Here $M(u,v)=(u-v)/(\log u-\log v)$, with $M(u,u)=u$, and pairings are complex Hilbert–Schmidt pairings. Thus $J$ is the actual ordered ordinary-Petz derivative, rather than an independently chosen quadratic correction.

**Theorem 679.1 (Explicit resonant potentials and strict SOS).** Suppose $a=\eta x$, $b=\eta y$, $\eta>0$. Define the scalars

$$
 \mu=M(x,y),\quad s=\sqrt{xy},\quad D_*=\mu/2-s^2,\quad
 t_*=s(\mu-s),\quad \Delta=t_*^2/D_*,\quad
 C_*=t_*-\Delta,\quad L_*=1/2-\mu.
$$

The positive definite potentials

$$
 X=\eta\operatorname{diag}(x^2/2-t_*,\,xy/2+t_*),\qquad
 Y=\eta\operatorname{diag}(xy/2,\,y^2/2)
\tag{679.2}
$$

have traces $a/2,b/2$. For every complex retained block $H'=\left(\begin{smallmatrix}u&v\\w&z\end{smallmatrix}\right)$, their exact slack is

$$
 \begin{aligned}
 &\operatorname{Tr}(XH'H'^*)+\operatorname{Tr}(YH'^*H')
                          -\Gamma_{a,b,0}(H)\\
 &\qquad=\eta\bigl[(xL_*-t_*)|u|^2+(yL_*+t_*)|z|^2
                         +L_*|v|^2+C_*|v-w|^2\bigr].
 \end{aligned}
\tag{679.3}
$$

All four coefficients on the right are strictly positive. Reversing $a,b$ exchanges $X,Y$ and replaces $H$ by its adjoint.

Proof. Let $f=(F_0)'_{+-}$, so $|f|=h/(x-y)$. The diagonal entries of $J'$ vanish, and its off-diagonal entries are

$$
 f[k_1/\mu_{a,b}-(cy+dx)],\qquad
 f[k_2/\mu_{a,b}-(cx+dy)].
$$

For $\eta=1$, resonance gives $k_1=\mu/2$, $k_2=s^2$, $cy+dx=1-s$, $cx+dy=s$. The normalized correction vector on $(v,w)$ is therefore, up to a common sign, $(-(D_*-t_*),-t_*)/\sqrt{D_*}$. Consequently

$$
 \Gamma_{x,y,0}(H)=\mu x|u|^2+\mu y|z|^2
 +(\mu-s^2-2t_*+\Delta)|v|^2+(s^2+\Delta)|w|^2
                         +2C_*\operatorname{Re}(\overline v w).
\tag{679.4}
$$

Substitution proves (679.3). To check strictness, the logarithmic-mean inequalities and a sharper comparison give

$$
 s<\mu<1/2,\qquad \mu<\frac{1+2s}{4},\qquad
 0<t_*<sL_*,\qquad D_*-t_*=\mu(1/2-s)>0.
$$

Indeed write $x=s e^v$, $y=s e^{-v}$, $v>0$. The sharper comparison is $2\tanh(v/2)<v$, following from $(\tanh u)'<1$ for $u>0$; the other mean inequalities follow from $\sinh v>v$ and $\tanh v<v$. Thus $D_*>t_*>0$, $C_*=t_*(1-t_*/D_*)>0$, and $xL_*-t_*>0$ since $x>s$. Also $t_*<s(1/2-s)\le1/16$, whereas $x^2/2>1/8$, proving positivity of the only potentially problematic entry of $X$. The remaining entries and $yL_*+t_*$ are positive. Finally $\mathcal K$ scales by $\eta$, $J$ is unchanged and $\kappa$ scales by $1/\eta$, proving the stated homogeneity.

## 680. Full physical bound on every resonant rectangle

**Theorem 680.1 (Arbitrary resonant multiplicities).** In the physical support of Theorem 667.1 let

$$
 \omega=aI_m\oplus bI_n\oplus\omega_s,\qquad
 a=\eta x,\quad b=\eta y,\quad m,n\ge1,\qquad
 M_{\rm act}=ma+nb\le1.
$$

The spectator is any fixed faithful block, or is absent. Allow arbitrary simultaneous complex cross links between these two subspaces, with the adjoint completions and both independent $W$ orientations of §667; all other perturbations vanish. Every direction with $\mathcal Q>0$ satisfies

$$
 \frac{2\|E\|_1^2}{\mathcal Q}
 \le M_{\rm act}\left(2+4q+\frac{4h^2}{q}\right)
 =M_{\rm act}\left(6-\frac{4\det P}{q}\right)<6.
\tag{680.1}
$$

There is no bound on the resonant ratio $x/y$, and no equality of the multiplicities is required.

Proof. Use the one shared rectangular contraction $H=(H_{ij})$ of (667.5). Its block marginals satisfy

$$
 \sum_jH_{ij}H_{ij}^*\le I_2,\qquad
 \sum_iH_{ij}^*H_{ij}\le I_2.
$$

Use the same conjugated-back potentials (679.2) on every link. Positivity and their half traces give

$$
 \sum_{i,j}\Gamma_{a,b,0}(H_{ij})
 \le m\operatorname{Tr}X+n\operatorname{Tr}Y=M_{\rm act}/2.
\tag{680.2}
$$

For the full physical $W$ term, work in the collapse basis and put $w_P=(h,q)^{\mathsf T}$. The actual matrices are $`A_\alpha=e_0w_P^*`$ and $`A_\beta=w_Pe_0^*`$. Hence

$$
 \begin{aligned}
 \sum_{i,j}\Gamma_W(H_{ij})
 &=\frac1q\sum_{i,j}\bigl[b|e_0^*H_{ij}w_P|^2
                              +a|w_P^*H_{ij}e_0|^2\bigr]\\
 &\le\frac1q\sum_{i,j}\bigl[b\,w_P^*H_{ij}^*H_{ij}w_P
                              +a\,w_P^*H_{ij}H_{ij}^*w_P\bigr]\\
 &\le M_{\rm act}(q+h^2/q).
 \end{aligned}
\tag{680.3}
$$

Thus the $b$-weighted term charges column marginals and the $a$-weighted term charges row marginals. The squared-dual factor four in (667.5) proves (680.1). This sums one shared norm dual over the complete rectangle, including unequal multiplicities, without choosing separate maximizing tests for its links.

The physical realization and positivity are those proved in (667.1)–(667.7). These are bounds for the full trace norm with natural logarithms and exact retained marginals, in the fixed-faithful iterated collapsed limit, or the qualified joint limit $\sqrt\tau(1+|\log\tau|)=o(|t|)$, including $\tau=t^6$. They are not uniform assertions for a moving spectral floor or finite displacement. For $h=0$, use the separate all-support Theorem 671.2 rather than dividing by $\kappa=0$.

## 681. Equal-weight necessity and a physical shared-endpoint obstruction

**Proposition 681.1 (Unique equal-weight half-trace potentials).** If $a=b=A>0$, the only Hermitian $X,Y$ of traces $A/2,A/2$ satisfying

$$
 \Gamma_{A,A,0}(H)\le\operatorname{Tr}(XHH^*)+
                              \operatorname{Tr}(YH^*H)
 \quad\text{for every }H\in M_2(\mathbb C)
\tag{681.1}
$$

are $X=Y=AP/2$, which are positive definite.

Proof. Set $\ell=M(x,y)$. In the retained eigenbasis the actual source gives

$$
 \Gamma_{A,A,0}(H)/A=x|u|^2+y|z|^2
       +\ell(|v|^2+|w|^2)+(1-2\ell)|v+w|^2/4.
\tag{681.2}
$$

For $X=Y=AP/2$ the slack is $A(1-2\ell)|v-w|^2/4\ge0$, proving sufficiency. For necessity let $\mathcal T\ge0$ be the self-adjoint slack operator on $M_2(\mathbb C)$. Each of $I$, $Z_0=\operatorname{diag}(1,-1)$ and $S_0=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ has both sides of (681.1) equal to $A$. A zero of a positive quadratic form lies in its operator kernel. Thus $\mathcal T I=0$ gives $X+Y=AP$; $\mathcal T Z_0=0$ gives $XZ_0+Z_0Y=APZ_0$, forcing $X,Y$ diagonal; and $\mathcal T S_0=0$ gives $XS_0+S_0Y=(A/2)S_0$. These equations and the two traces force $X=Y=AP/2$, excluding complex off-diagonal alternatives as well.

**Theorem 681.2 (Failure of shared half-trace source potentials).** For every coherent faithful $P$, take the faithful environmental density

$$
 \omega=\operatorname{diag}(x/2,x/2,y/2,y/2).
$$

There are no positive semidefinite matrices $L_i,R_i$, with $\operatorname{Tr}L_i=\operatorname{Tr}R_i=\omega_i/2$, such that every oriented link $i<j$ obeys

$$
 \Gamma_{\omega_i,\omega_j,0}(H)
 \le\operatorname{Tr}(L_iHH^*)+\operatorname{Tr}(R_jH^*H)
 \quad\text{for all }H.
\tag{681.3}
$$

Indeed, at resonance $a=\eta x,b=\eta y$, the test $H'=E_{-+}$ satisfies

$$
 \operatorname{Tr}((aP/2)HH^*)+\operatorname{Tr}((bP/2)H^*H)=\eta xy,
 \qquad \Gamma_{a,b,0}(H)=\eta(xy+\Delta)>\eta xy.
\tag{681.4}
$$

The equal-weight link $(1,2)$ forces $L_1=xP/4$, and $(3,4)$ forces $R_4=yP/4$, by Proposition 681.1. Link $(1,4)$ contradicts (681.4) with $\eta=1/2$. This permits different left and right potentials and dependence on each individual environmental eigenvector; neither freedom avoids the obstruction.

An exact physical fixture makes the source restriction explicit. Choose

$$
 P=\begin{pmatrix}1/2&3/10\\3/10&1/2\end{pmatrix},\quad
 x=4/5,\quad y=1/5,\quad
 \omega=\operatorname{diag}(2/5,2/5,1/10,1/10),\quad L_4=\log4.
$$

Then $\mu=3/(5L_4)$, $D_*=3/(10L_4)-4/25$, $t_*=6/(25L_4)-4/25$, and

$$
 \Delta=\frac{8(3-2L_4)^2}{25L_4(15-8L_4)},\qquad
 0.003053382282666855<\Delta<0.003053382282666857.
\tag{681.5}
$$

For link $(1,4)$ the common-potential cost is $2/25$, and the actual source excess is $\Delta/2>0.0015266911413334275$. With the real eigenvectors $|\pm\rangle=(1,\pm1)^{\mathsf T}/\sqrt2$, the test is the collapse-basis matrix

$$
 H=|{-}\rangle\langle{+}|=\frac12\begin{pmatrix}1&1\\-1&-1\end{pmatrix}.
$$

Use the actual maps at $a=2/5,b=1/10$, writing $\widehat\mu=\mu/2$. They have $J'_{-+}=-t_*/(2\mu)$ and $\widehat\kappa=D_*/(2\mu^2)$. The source Riesz representative, with $W=0$, is

$$
 \begin{gathered}
 Z=\mathcal K_{a,b}H,\qquad
 s_0=\langle J,H\rangle/\widehat\kappa=-\mu t_*/D_*,\qquad
 u=s_0,\quad v=0,\qquad
 T=Z+\mathcal K_{a,b}(\operatorname{diag}(s_0,0))/\widehat\mu,\\
 F=Z+Js_0,\qquad
 \mathcal E=\langle Z,\mathcal K_{a,b}^{-1}Z\rangle
                    +\widehat\kappa|s_0|^2
       =\operatorname{Re}\langle H,F\rangle
       =\frac12(xy+\Delta)>0.
 \end{gathered}
\tag{681.6}
$$

Explicitly set $D=T\otimes|1\rangle\langle4|+T^*\otimes|4\rangle\langle1|$, $U=s_0(|1\rangle\langle4|+|4\rangle\langle1|)$ and $V=W=0$. These are Hermitian where required, with $\operatorname{Tr}_E D=0$ and all reference means zero. For $B_1=\operatorname{diag}(U,0)$,

$$
 P\otimes\omega+tD\ge(1/50-|t|\|D\|)I,\qquad
 I_2\otimes\omega+tB_1\ge(1/10-|t|\|B_1\|)I.
$$

Both are positive for sufficiently small $|t|$; the reference congruence of §667 preserves faithfulness and the exact marginals. Its physical loss is $\mathcal Q=2\mathcal E>0$. Thus (681.4) is witnessed by the genuine physical source Riesz direction, not an arbitrary positive correction.

The supplied `petz/proof.txt` is the derivation of this batch (repo-derived), using the physical source (667.1)–(667.7) at Theory revision `e9313f8bc8eba08440ab251a57fcb161a2955015`. Its adjacent exact `replay.py`, rerun with Python 3.12 and SymPy, verifies the source coefficients, resonant SOS, traces, uniqueness equations and physical Riesz identities. The numerical enclosure in (681.5) follows by rational interval arithmetic from

$$
 l_N=4\sum_{j=0}^{N-1}\frac1{3^{2j+1}(2j+1)},\qquad
 0<\log4-l_N<\frac{4}{3^{2N+1}(2N+1)}\frac98,\qquad N=64.
$$

The universal inequalities are proved above; this replay uses no optimizer. The ordinary-Petz setting and external source attribution remain those of §667 and [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2). No literature-novelty or Lean/kernel-verification claim is made. The obstruction concerns only shared half-trace $\Gamma_0$ endpoint potentials: it neither rules out a full-$\Gamma$ certificate using $W$ slack, as in §676, nor changes the bounded-contrast all-support bound or half-mass equality result of §§677–678. General coherent all-support contrasts are not resolved by this append.

## 追加锚（本行以下为增补区）

## 682. Uniform finite-displacement ordinary Petz theorem

**Theorem 682.1 (Common bounded-contrast moving-floor bound).** Let
$$
 P=\begin{pmatrix}p&h\\h&q\end{pmatrix}>0,
 \qquad p+q=1,\qquad h>0,
$$
and put
$$
 r=\sqrt{(p-q)^2+4h^2},\qquad L=h^2/q,
 \qquad C_P=2+4q+4L.
$$
For $0<\tau\leq1/4$, let $Q_\tau=\operatorname{diag}(1-\tau,\tau)$.  Write the
actual faithful reference in retained-block form
$$
 \sigma_\tau=(Q_\tau^{1/2}\otimes I_E)
 \begin{pmatrix}B&C\\ C^*&F\end{pmatrix}
 (Q_\tau^{1/2}\otimes I_E)>0,
\tag{682.1}
$$
where the environmental coefficients of both $\rho$ and the middle matrix in
(682.1) are block diagonal for one common orthogonal decomposition
$$
 E=\bigoplus_jE_j.
$$
Assume
$$
 \operatorname{Tr}_E\rho=P,\qquad \operatorname{Tr}B=\operatorname{Tr}F=1,
 \qquad \operatorname{Tr}C=0.
\tag{682.2}
$$
In particular, $\sum_js_j=1$.  The operator norm below is the ordinary operator norm;
only the Hilbert--Schmidt norms carrying the subscript $j$ use the normalized trace.
No block is required to have the marginal in (682.2).  Set
$$
 n_j=\dim E_j,\qquad s_j=\operatorname{Tr}F_j>0,
 \qquad A_j={n_jF_j\over s_j},
$$
and use the normalized environmental trace $\operatorname{tr}_j=n_j^{-1}\operatorname{Tr}_{E_j}$, so
$\operatorname{tr}_jA_j=1$.  Suppose only that
$$
 {\lambda_{\max}(A_j)\over\lambda_{\min}(A_j)}\leq3
\tag{682.3}
$$
for every $j$, and define the local, normalized deviations
$$
 X_j={n_j\rho_j\over s_j}-P\otimes A_j,
 \quad U_j={n_j(B_j-F_j)\over s_j},
 \quad W_j={n_jC_j\over s_j}.
\tag{682.4}
$$
Let
$$
 \eta_j^2=\|X_j\|_{2,j}^2+\|U_j\|_{2,j}^2+\|W_j\|_{2,j}^2,
 \qquad \varepsilon=\max_j(\|X_j\|+\|U_j\|+\|W_j\|),
$$
where $\|\cdot\|_{2,j}^2=\operatorname{tr}_j(\cdot^*\cdot)$.  Put
$\delta_\tau=\sqrt\tau(1+|\log\tau|)$.  There is $\varepsilon_0(P)>0$ such that, if
$\varepsilon<\varepsilon_0(P)$ and $\varepsilon+\delta_\tau$ is sufficiently small depending only on $P$, then the actual ordinary Petz map for the exact partial trace is
$$
 \mathcal R_{\sigma_\tau,T}(A)=
 \sigma_\tau^{1/2}\bigl(Q_\tau^{-1/2}AQ_\tau^{-1/2}\otimes I_E\bigr)\sigma_\tau^{1/2},
 \qquad T=\operatorname{Tr}_E,
\tag{682.5}
$$
because $\operatorname{Tr}_E\sigma_\tau=Q_\tau$.  With
$$
 \Delta_\tau=D(\rho\|\sigma_\tau)-D(P\|Q_\tau),
 \qquad
 e_\tau=\|\rho-\mathcal R_{\sigma_\tau,T}(P)\|_1,
\tag{682.6}
$$
if $L\geq r^2/2$, one has, whenever $\Delta_\tau>0$,
$$
 {e_\tau^2\over\Delta_\tau}
 \leq C_P+O_P(\varepsilon+\delta_\tau).
\tag{682.7}
$$
If $L<r^2/2$, the same assertion holds with the padded coefficient
$$
 C_P^{\rm pad}=C_P+4\bigl(r^2/2-L\bigr)=2+4q+2r^2,
\tag{682.8}
$$
using the padded tangent inequality of Theorem 677.1.  Constants are independent of
the number and dimensions of blocks, all masses $s_j$, the smallest eigenvalue of
the full $F$, and the value of the positive loss.  In particular, no relative rate
between $\tau$ and $\varepsilon$, and no positive floor for the quadratic loss,
is part of the admissible domain.

The block hypothesis is genuinely spectral: (682.3) is imposed inside each common
block, while the masses $s_j$ are arbitrary.  It permits noncommuting $\rho_j,B_j,C_j,F_j$
within a block.  Leakage between distinct decompositions is outside this theorem.

## 683. Resolvents, affine cancellation, and the finite collapse loss

Fix one block and suppress its index.  Write $A=A_j$, $R=P\otimes A$,
$T_\tau=Q_\tau^{1/2}\otimes I$, and
$$
 E=\begin{pmatrix}U&W\\W^*&0\end{pmatrix},
 \qquad S_0=T_\tau(I\otimes A)T_\tau,
 \qquad \sigma'=S_0+T_\tau ET_\tau.
$$
The contrast assumption gives $(1/3)I\leq A\leq3I$.  For $z>0$ set
$$
 G_z=(I\otimes A+zT_\tau^{-2})^{-1},\qquad V_z=T_\tau^{-1}G_z.
\tag{683.1}
$$
The two retained diagonal blocks of $G_z$ are $(A+z/q_i)^{-1}$, and those of
$V_z$ are $\sqrt{q_i}(q_iA+z)^{-1}$, with $q_0=1-\tau$, $q_1=\tau$.
The resolvent Neumann expansion of $(\sigma'+z)^{-1}$ has degree-$k$ term
$$
 (-1)^kV_zE(G_zE)^{k-1}V_z.
\tag{683.2}
$$
Since $\|G_z\|\leq(c+z)^{-1}$, $c=1/3$, and $\varepsilon<c/2$, normalized
Schatten Hölder estimates and
$$
 \|V_z\|^2\leq\sum_{i=0}^1{q_i\over(cq_i+z)^2},
 \qquad \int_0^\infty{dz\over(c+z)^2}={1\over c},
$$
give a convergent expansion uniformly in $\tau$.  Consequently
$$
 \log\sigma'-\log S_0=\Lambda_\tau(E)-M_\tau(E)+\operatorname{Rem}_\tau(E),
\tag{683.3}
$$
where
$$
 \Lambda_\tau(E)=\int_0^\infty V_zEV_z\,dz,qquad
 M_\tau(E)=\int_0^\infty V_zEG_zEV_z\,dz,
\tag{683.4}
$$
and, with constants independent of $\tau$,
$$
 \|\operatorname{Rem}_\tau(E)\|_1\leq C\varepsilon\|E\|_2^2,
 \qquad
 \|M_\tau(E)\|_2\leq C\varepsilon\|E\|_2.
\tag{683.5}
$$
The two factors of $E$ in the first estimate are taken in normalized Hilbert--Schmidt
norm and all remaining factors in operator norm; the second estimate uses one
Hilbert--Schmidt factor.  This also records why no environmental spectral floor enters
the constants.

The first variation has
$$
 \Lambda_\tau(E)_{00}=L_AU,\qquad \Lambda_\tau(E)_{11}=0,
$$
and every off-diagonal map has norm at most
$$
 \int_0^\infty {\sqrt{q_0q_1}\,dz\over(cq_0+z)(cq_1+z)}
 \leq C\delta_\tau.
\tag{683.6}
$$
Tracing against $R$, in an eigenbasis of $A$, gives the exact coefficient
$$
 \operatorname{tr}(R\Lambda_\tau(E))
 =p\operatorname{tr}_A U+2h\kappa_\tau\operatorname{Re}\operatorname{tr}_A W,
\qquad
 \kappa_\tau={\sqrt{q_0q_1}(\log q_0-\log q_1)\over q_0-q_1}.
\tag{683.7}
$$
The substitution $z=a_i u$ on each environmental eigenvalue shows that (683.7)
is independent of the scale and of the eigenvalue of $A$.  The source entropy
expansion supplies $\operatorname{tr}X$ as its affine term after the retained and
environmental logarithms cancel.

The cancellation is global and exact.  From (682.2) and (682.4), with no blockwise
marginal assumption,
$$
 \sum_js_j(\operatorname{id}\otimes\operatorname{tr}_j)X_j=0,qquad
 \sum_js_j\operatorname{tr}_jU_j=0,qquad
 \sum_js_j\operatorname{tr}_jW_j=0.
\tag{683.8}
$$
Thus the weighted sum of $\operatorname{tr}X_j$, and the weighted sum of the reference
affine expression
$$
 p\operatorname{tr}_{j}U_j+2h\kappa_\tau\operatorname{Re}\operatorname{tr}_{j}W_j,
\tag{683.9}
$$
vanish exactly before division by $\Delta_\tau$.  This is the point at which the
actual global marginals replace the stronger and unnecessary local marginal equalities.

The $00$ term of $M_\tau$ with two $U$'s is, after rescaling, the usual
$$
 J_A(U)=\int_0^\infty(A+z)^{-1}U(A+z)^{-1}U(A+z)^{-1}\,dz.
$$
The terms with one $U$ and one $W$ are $O(\delta_\tau\|U\|_2\|W\|_2)$.  The extra
$00$ term with $W,W^*$ is
$O(\tau(1+|\log\tau|)\|W\|_2^2)$.  In the $11$ term, substitute $z=q_1u$ and replace
$(A+q_1u/q_0)^{-1}$ by $A^{-1}$; the difference is bounded by
$C\min(\tau u,1)$, and its envelope $(c+u)^{-2}$ integrates to
$O(\tau(1+|\log\tau|))$.  The exact identities
$$
 \operatorname{tr}_A(AJ_A(U))={1\over2}\operatorname{tr}_A(UL_AU),
 \qquad \operatorname{tr}_A(AL_AZ)=\operatorname{tr}_AZ
\tag{683.10}
$$
follow respectively from the homogeneous entropy Hessian and the resolvent trace
identity.
The $11$ term with $W^*,W$ is
$L_A(W^*A^{-1}W)+O(\tau(1+|\log\tau|)\|W\|_2^2)$ in trace norm.

## 684. The recentered quadratic energy and uniform coercivity

**Lemma 684.1 (Uniformly coercive energy).** After (683.8) cancels every affine contribution, the block expansion is
$$
 \Delta_\tau={1\over2}\sum_js_jQ_j
 +O_P\!\left((\varepsilon+\delta_\tau)\sum_js_j\eta_j^2\right),
\tag{684.1}
$$
where
$$
 \begin{aligned}
 Q_j={}&\langle X_j,L_RX_j\rangle
 -2\operatorname{Re}\operatorname{tr}\bigl(X_j\operatorname{diag}(L_{A_j}U_j,0)\bigr)\\
 &+p\operatorname{tr}_{A_j}(U_jL_{A_j}U_j)
 +2q\operatorname{tr}_{A_j}(W_j^*A_j^{-1}W_j),
 \end{aligned}
\tag{684.2}
$$
and $L_R,L_A$ are the logarithmic-resolvent Hessians at $P\otimes A_j$ and
$A_j$, respectively.  Equation (684.2) is exactly the §660.1 physical quadratic
energy with $V=0$, now valid for blocks with arbitrary local marginals.
Explicitly, $L_A(Y)=\int_0^\infty(A_j+z)^{-1}Y(A_j+z)^{-1}\,dz$, and
$L_R$ is the same resolvent differential with $A_j$ replaced by $P\otimes A_j$.

For completeness, diagonalize $A_j$ and apply the completion (667.6) to every
environmental entry, including real constrained diagonal entries.  Recenter at the
actual environmental base by setting
$$
 Z_j=X_j-K_{R_j}\!\left(\operatorname{diag}(L_{A_j}U_j,0)\right).
$$
The eigenvalues of $P\otimes A_j$ lie in a compact positive interval depending only
on $P$, so the change from $X_j$ to $Z_j$ and its inverse are uniformly bounded
in normalized Hilbert--Schmidt norm.  For an entry with environmental eigenvalues
$a,b\in[1/3,3]$, write
$$
 \mu=M(a,b),\qquad
 k=M(a\lambda_+,b\lambda_-)+M(a\lambda_-,b\lambda_+),
\tag{684.3}
$$
where $\lambda_\pm=(1\pm r)/2$ and $M$ is the logarithmic mean.  For
$0<t<1$, strict weighted arithmetic--geometric mean gives
$$
 \lambda_+^t\lambda_-^{1-t}+\lambda_-^t\lambda_+^{1-t}<1
 \quad(h>0).
$$
After multiplication by $a^tb^{1-t}$ and integration, this proves $k<\mu$,
including $a=b$.  Hence the completed $U$-coefficient
$$
 {h^2(\mu-k)\over r^2\mu^2}
\tag{684.4}
$$
has a strictly positive minimum on $[1/3,3]^2$.  The $W$-coefficient is uniformly
positive because $2q/A_j$ is.  The completed quadratic form therefore obeys
$$
 Q_j\geq c_P\eta_j^2,qquad c_P>0,
\tag{684.5}
$$
uniformly in dimension, block mass, scale, and the full environmental floor.  This
recentring at the actual $F_j$, rather than at a common product reference, removes
the apparent null directions caused by a moving floor.

## 685. Uniform ordinary-return expansion and the full trace norm

**Lemma 685.1 (Uniform square-root quotient).** Set
$$
 K_\tau=\sigma'^{1/2}T_\tau^{-1},\qquad K_0=I\otimes\sqrt A.
$$
The square-root integral and the same Neumann expansion give
$$
 K_\tau=K_0+\Psi_\tau(E)+O_2(\varepsilon\|E\|_2),
 \qquad \|K_\tau-K_0\|\leq C\varepsilon.
\tag{685.1}
$$
For every retained block pair $(i,k)$, the endpoint integral is exactly
$$
 {1\over\pi}\int_0^\infty
 {z^{1/2}\sqrt{q_i}\,dz\over(cq_i+z)(cq_k+z)}
 ={\sqrt{q_i}\over\sqrt{cq_i}+\sqrt{cq_k}}
 \leq {1\over\sqrt c}.
\tag{685.2}
$$
After $z=v^2$, this is a partial-fractions identity, with the repeated-parameter
case obtained by continuity.  The degree-$m$ term in a retained block has normalized
Hilbert--Schmidt norm at most
$$
 4c^{-1/2}\|E\|_2(\|E\|/c)^{m-1},
\tag{685.3}
$$
and the analogous operator estimate uses $\|E\|$.  Summing the geometric series
gives (685.1) uniformly, including when $q_1=\tau$ tends to zero.

In an eigenbasis of $A$, the Sylvester multiplier for the first derivative is
$$
 {\sqrt{q_i}\over\sqrt{q_i a}+\sqrt{q_k b}}.
\tag{685.4}
$$
It follows, uniformly for $a,b\in[1/3,3]$, that $\Psi_\tau(E)$ differs in normalized
Hilbert--Schmidt norm by $O(\sqrt\tau\|E\|_2)$ from
$$
 L_1=\begin{pmatrix}D\sqrt A(U)&A^{-1/2}W\\0&0\end{pmatrix}.
\tag{685.5}
$$
Here $D\sqrt A(U)$ denotes the Fréchet derivative of the positive square root.
The upper retained derivative remains bounded away from zero, while the lower one is
$O(\sqrt\tau)$.  Therefore the ordinary return, in each physical block, satisfies
$$
 e_\tau\leq\sum_js_j\|E_j^{\rm lin}\|_1
 +C(P)(\varepsilon+\delta_\tau)\sum_js_j\eta_j,
\tag{685.6}
$$
where
$$
 E_j^{\rm lin}=X_j-L_1(P\otimes\sqrt{A_j})
 -(P\otimes\sqrt{A_j})L_1^*.
\tag{685.7}
$$
The estimate uses operator times Hilbert--Schmidt products and
$\|Y\|_1\leq\sqrt2\|Y\|_2$ on the two retained levels.

Theorem 677.1, applied to each normalized block, gives the tangent inequality
$$
 \|E_j^{\rm lin}\|_1^2\leq {C_P\over2}Q_j
\tag{685.8}
$$
when $L\geq r^2/2$, and the same formula with $C_P^{\rm pad}$ in the padded case.
Its proof already drops local partial-trace restrictions on the direction, so (685.8)
does not add a hidden blockwise marginal premise.

## 686. Division at vanishing loss, sharpness, and scope

Let $Q_{\rm tot}=\sum_js_jQ_j$.  Since $\sum_js_j=1$, (684.5), (685.6), and
mass-weighted Cauchy--Schwarz give
$$
 \Delta_\tau\geq\bigl(\tfrac12-C(P)(\varepsilon+\delta_\tau)\bigr)Q_{\rm tot},
\tag{686.1}
$$
and
$$
 e_\tau\leq
 \left(\sqrt{C_P/2}+C(P)(\varepsilon+\delta_\tau)\right)\sqrt{Q_{\rm tot}}.
\tag{686.2}
$$
If $Q_{\rm tot}=0$, coercivity forces $X_j=U_j=W_j=0$ for every positive-mass
block, and the exact score has both zero loss and zero return error.  Otherwise divide
(686.2) squared by (686.1).  This proves (682.7) without dividing by a local loss,
without a lower bound on $Q_{\rm tot}$, and without imposing any order relation
between $\tau$ and $\varepsilon$.  The same argument with $C_P^{\rm pad}$ proves
(682.8).

The coefficient is jointly sharp as $\varepsilon,\tau\to0$.  Choose the ordinary
faithful tangent attaining $C_P$ at the tracial two-level environment from
Corollary 677.2, shrink its directions, and let $\tau\downarrow0$.  Equivalently,
use any collection of tracial blocks with equal source and reference block masses.
The weighted quadratic energy and weighted trace norm then reproduce that fixture;
extra blocks may be assigned arbitrarily small masses, so the full environmental
spectral floor tends to zero.  The path $\tau=t^6$ is admissible, but no such path
condition is required by the finite-displacement theorem.  Sharpness here is a joint
limiting uniform statement in the retained coherence class, not equality at each
finite displacement.

The proof concerns the actual finite-$\tau$ ordinary Petz expression (682.5), the
exact environmental partial trace, and full trace norm.  It allows arbitrary block
masses and local normalized operator deviations, while requiring one common bounded-
contrast decomposition.  It makes no assertion for spectral-tail leakage between
blocks, for a noncommon decomposition, or for a relative-rate regime beyond the
smallness condition on $\varepsilon+\delta_\tau$.  The source proof is
`../petz-uniform-moving-floor-proof.txt`; the refinement audit is retained with the
owner.  No Lean or kernel verification is claimed here.

## 687. A uniform comparison of repeated physical experiments

**Theorem 687.1 (One decoder for all labels and all copy counts).** Fix a common reference $\sigma_\tau$ and common environment decomposition as in the finite-loss theorem above. Let $\rho_i$ be the states of an experiment with exact retained states $P_i$ and let $\Delta_i$ be their data-processing losses against this reference. Suppose all $P_i$ lie in a compact faithful retained family in the stated domain with $\inf_i |(P_i)_{01}|>0$, and that the normalized perturbation bounds hold uniformly for the same decomposition. Write $\widehat\rho_i=\mathcal R_{\sigma_\tau}(P_i)$ for the ordinary Petz return, $d_0=\sup_i\Delta_i$, and $F(\rho,\eta)=\|\sqrt\rho\sqrt\eta\|_1$ for root fidelity. There are finite constants $K_1,K_2$ depending only on the retained bounds, such that

$$
 D(\rho_i\Vert\widehat\rho_i)\le K_1\Delta_i,\qquad
 1-F(\rho_i,\widehat\rho_i)\le K_2\Delta_i.
$$

For each positive integer $N$, the environmental partial trace compares the full experiment to the retained experiment exactly. The ordinary Petz channel for the common reference gives the reverse error bound

$$
 \sup_i\tfrac12\|\rho_i^{\otimes N}-\mathcal R_{\sigma_\tau}^{\otimes N}(P_i^{\otimes N})\|_1
 \le \sqrt{1-e^{-K_1Nd_0}}.
$$

This is also a bound on the gap between their optimized risks for decision losses in $[0,1]$, by applying the same channel to every label and composing with a full-experiment measurement. In a limit with $d_0\to0$ and $Nd_0\to s<\infty$, the comparison bound tends to $\sqrt{1-e^{-K_1s}}$, allowing arbitrary motion of the environmental spectral floor in the theorem's domain.

Proof. Let $U$ be a diagonal phase on the retained qubit and write $\widetilde U=U\otimes I$. In the ordinary recovery formula, substitution of $\sqrt{\widetilde U\sigma_\tau\widetilde U^*}=\widetilde U\sqrt{\sigma_\tau}\widetilde U^*$ and $UQ_\tau=Q_\tau U$ gives

$$
 \mathcal R_{\widetilde U\sigma_\tau\widetilde U^*}(UP_iU^*)
 =\widetilde U\mathcal R_{\sigma_\tau}(P_i)\widetilde U^*.
$$

Thus using a phase to make each coherent entry real is a change of coordinates in the estimate. Undoing it yields the common decoder $\mathcal R_{\sigma_\tau}$ for every label. The environmental block and relative operator norm hypotheses are invariant under the same conjugation.

In each normalized block both the source $\rho'_i$ and the return $\widehat\rho'_i$ have spectra in a common interval $[c_*,C_*]\subset(0,\infty)$. The source has this property by proximity to $P_i\otimes A_j$. The return has it by the uniform operator norm bound on the square-root quotient and its proximity to $I\otimes\sqrt{A_j}$. Their normalized Hilbert–Schmidt difference is bounded by a constant times the local energy norm $\eta_j$. All these constants can be uniform on the retained family by the compactness used in the coercivity estimate.

The second-order Bregman difference of $\operatorname{tr}X\log X$ between the two normalized blocks bounds the relative entropy contribution after subtracting $\operatorname{tr}(\rho'_i-\widehat\rho'_i)$. On the entire segment the logarithmic differential has Hilbert–Schmidt operator norm at most $1/c_*$. Therefore this Bregman difference is bounded by $\|\rho'_i-\widehat\rho'_i\|_2^2/(2c_*)$. Local scalar log factors cancel, and the subtracted affine traces cancel after summation with block masses since both actual states have trace one. The bound on the mass-weighted energy norm by $\Delta_i$ gives the relative entropy claim.

For the fidelity claim, $D_0=\sqrt{\rho'_i}-\sqrt{\widehat\rho'_i}$ solves $\sqrt{\rho'_i}D_0+D_0\sqrt{\widehat\rho'_i}=\rho'_i-\widehat\rho'_i$. The left and right eigenbases give $\|D_0\|_2\le\|\rho'_i-\widehat\rho'_i\|_2/(2\sqrt{c_*})$. The mass-weighted sum of these squares is the actual squared Hilbert–Schmidt distance of the square roots. Its half is $1-\operatorname{Re}\operatorname{Tr}\sqrt{\rho_i}\sqrt{\widehat\rho_i}$, which bounds $1-F(\rho_i,\widehat\rho_i)$. This gives $K_2\Delta_i$. We also have $F(\rho,\eta)\ge e^{-D(\rho\Vert\eta)/2}$. Indeed, in eigenbases of $\rho$ and $\eta$, set $p_{uv}=\lambda_u(\rho)|\langle u,v\rangle|^2$ and $q_{uv}=\lambda_v(\eta)|\langle u,v\rangle|^2$. Their classical relative entropy equals $D(\rho\Vert\eta)$, and Jensen's inequality gives $\sum_{uv}\sqrt{p_{uv}q_{uv}}\ge e^{-D(\rho\Vert\eta)/2}$. The sum equals $\operatorname{Tr}\sqrt\rho\sqrt\eta$, which is at most root fidelity. Multiplicativity of root fidelity and the trace distance–fidelity inequality yield the bound for every $N$.

## 追加锚（本行以下为增补区）
