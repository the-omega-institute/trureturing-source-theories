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
