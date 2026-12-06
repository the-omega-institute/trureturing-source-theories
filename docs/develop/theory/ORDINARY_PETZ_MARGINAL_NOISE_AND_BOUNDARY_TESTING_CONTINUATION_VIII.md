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
