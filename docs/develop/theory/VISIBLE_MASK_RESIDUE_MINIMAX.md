# Visible-mask minimax decoding and exact truncated residue-channel exceptions

## 1. Source objects and scope

The sexagenary residue example in MMM Books'
[Sunzi's Remainder Theorem and Single-Channel Residue Erasure Recovery](https://github.com/the-omega-institute/mmm-books/blob/9fbca3d64f42aefc95dfb7278aa59ce52e09ae58/books/omega-xuanxue/en/ch04-s02-sunzi-chinese-remainder-bijection-and-erasure-decoding.md),
file blob 9641c268202a728c63d62975dd3f6876ee2f4136, studies the actual
three coprime channels (3,4,5) of the ring Z/60. Its Lean theorem
[ResidueCodeDynamicRange.agree_on_iff_prod_dvd](https://github.com/the-omega-institute/trureturing/blob/1814116ee1c7898eda54504ee12e6a04a34932e2/D5/S3/Arith/Coding/ResidueCodeDynamicRange.lean),
blob 0e307b74da320a1e9dca44ad7d4a6e5f18f4981b, supplies the
selected-channel coprime product divisibility identity. The actual
[FiniteFibreMinimax](https://github.com/the-omega-institute/trureturing/blob/1814116ee1c7898eda54504ee12e6a04a34932e2/D5/S3/Combinatorics/FacialRandomEmbeddings/FiniteFibreMinimax.lean),
blob b3bc2503e6484ac6cf0343ec520ee34ab0a6f8f9, gives the exact
worst-message deficiency for a deterministic coarsening via its largest
fibre. This note extends that decision interface to a state-independent
**random visible mask on a shared hidden message**. This is a mathematical
damaged-reading model; no substitution errors, invisible mask, or
message-dependent mask probability are assumed.

## 2. The exact visible-mask minimax theorem

Let X be a nonempty finite message set, and let each mask S in a finite
menu have probability p_S≥0, with Σ p_S=1. The readout map for S is
r_S:X→Y_S. The mask is sampled independently of the message; the
decoder sees S and y=r_S(x) and may randomize. Its success at x is
the weighted sum of the probabilities assigned to the true x.
Define

    V = min_{∅≠A⊆X} [Σ_S p_S |r_S(A)|]/|A|.

**Theorem.** The optimal worst-message exact-guess success is exactly V.
A least favorable prior is uniform on a minimizing subset A; an optimal
randomized decoder exists, rational if the mask probabilities are rational.

**Prior proof.** Given prior π, the best Bayes success equals
Σ_S p_S Σ_y max_{x:r_S(x)=y} π(x). If A_t={x:π(x)>t}, the finite
layer-cake identity turns this into ∫₀^∞ Σ_S p_S|r_S(A_t)|dt.
By definition this is at least V∫₀^∞|A_t|dt=V.
The uniform distribution on a minimizing nonempty set attains equality.
Finite minimax proves the stated value and the least favorable prior form.
In particular the entire set X need not be least favorable.

**Constructive decoder proof.** Form a finite bipartite flow graph.
The source-to-observed-bucket edge for (S,y) has capacity p_S.
Its outgoing edges to each x consistent with the readout have capacity
larger than |X|. Each message x has an edge of capacity t to the
sink, where 0≤t≤1. To minimize a cut, no large edge need be cut
(the cut placing all messages on the source side has capacity |X|t).
If A is the set of messages on the sink side, every bucket incident to
A must be on the sink side, and other buckets can be placed on the
source side. The exact minimum cut for that choice is

    Σ_S p_S |r_S(A)| + (|X|−|A|)t.

By max-flow/min-cut, all message demands t are saturated exactly when
this is at least |X|t for every A, equivalently t≤V. At t=V assign
each observed bucket's outgoing flow divided by p_S to its messages
(for p_S>0); fill any unused row probability inside the nonempty
fibre. This defines a probability decoder achieving at least V
at every message. For p_S=0 the row may be arbitrary, without changing
success. Rational capacities have a rational max flow by multiplying
all capacities by a common denominator and using integer augmentation.
This proof also explains the connection to a finite capacitated
matching problem, not only to average-case loss.

For one mask the minimum ratio is the reciprocal of the largest fibre:
any A has |A|≤(max fibre size)|r(A)|, with equality for a largest
fibre. This matches the actual deterministic library result rather than
applying that result separately and averaging unrelated worst messages.

## 3. Residue-channel consequences

On X={0,...,K−1}, let channel i report x mod m_i for positive integer
moduli m_i, with readouts indexed by the visible mask. Agreement on
S is equivalent to divisibility of the difference by
L_S=lcm(m_i:i∈S), with L_empty=1. Thus |r_S(A)| is the count of
residues mod L_S occurring in A. Overlap of moduli causes no issue;
the product formula applies to pairwise coprime selections only.
Mask probabilities may be correlated provided the whole vector is
independent of x and its realization is visible.

On the complete cyclic range N=lcm of all moduli, each residue class
for S has N/L_S members. Uniform guessing within the observed
fibre has success L_S/N at each message under that mask, hence
V=E[L_S]/N by the full uniform prior. For any truncated K≥1,
the full uniform prior instead gives the upper bound
E[min(K,L_S)]/K, since a consecutive interval occupies exactly
min(K,L_S) residue classes; it is not always the minimax value.

If channel survival indicators are independent with probabilities q_i,
then for d|N,

    Pr(L_S divides d) = ∏_{i:m_i does not divide d}(1−q_i).

Divisor Möbius inversion gives its exact point law. For pairwise
coprime moduli E[L_S]=∏_i(1+(m_i−1)q_i). For the MMM example
(3,4,5) with q_i=1/2 and K=60, exact success is 1/4.
This concerns independent survivals, not the next fixed-one-mask law.

## 4. Exact all-range classification for the actual (3,4,5) channels

Take exactly one surviving channel, chosen uniformly among moduli 3,4,5.
Its identity is visible. Then for every positive integer K the minimax
success is

    V_K = [min(K,3)+min(K,4)+min(K,5)]/(3K),

**except exactly K=4,5,7**, where the respective values are 5/6,
3/4, and 5/9. The full-uniform prior bounds at these exceptions are
11/12, 4/5, and 4/7.

### 4.1 Finite certificate up to one period

There are twelve distinct channel-specific residue buckets. For a set B
of buckets put C_B(K) for the number of messages x<K all three of
whose readings belong to B. Taking B to be the realized buckets of
A and enlarging A to its closure cannot add to B and cannot
increase the ratio. Conversely the realized bucket count of the
closure cannot exceed |B|. Thus the exact ratio minimum is

    V_K = min_{B:C_B(K)>0} |B|/(3 C_B(K)).

Each message contributes a three-bit mask in the 12-bit bucket index.
Enumerating 4095 nonempty B for each K=1,...,60 proves the finite
part by exact integer/rational comparison, not floating LP. The
three minimizing witnesses can be taken respectively
A={0,3}, {0,1,3,4}, and {0,1,2,4,5,6}.
For K=4 a hand proof is immediate: channels 4 and 5 always recover
the message, channel 3 has the two-message ambiguous bucket {0,3}.
Give each probability 1/2 on that bucket. The pair has success
2/3+1/6=5/6, and the uniform two-message prior gives the same upper.

For K=5 and K=7 the three row-diagonal allocations below are explicit
rational primal witnesses. The vectors are listed in x increasing
order, and channels in the order 3,4,5. Within every nonempty
residue bucket their entries sum to one.

    K=5: denominator 4
    (3,1,4,1,3), (2,4,4,4,2), (4,4,4,4,4).

    K=7: denominator 3
    (3,2,1,0,1,2,0), (2,3,1,3,1,0,2), (0,0,3,3,3,3,3).

Every message has the respective total success at least 3/4 or 5/9;
the witnessed subset upper bound matches. For all other K≤60
the full-range uniform prior is optimal, as both the bucket
enumeration and independent integer flow saturations show.

### 4.2 Analytical extension to every K≥60

Write K=60q+r, q≥1, 0≤r<60. For a closed bucket condition B write
b_m for the number of selected residues mod m, b=b_3+b_4+b_5
and P=b_3 b_4 b_5. By the actual coprime CRT every selected tuple
occurs once in a full period: C_B(K)=qP+C_B(r).
If some b_m=0, the closure is empty. If all selected counts are
positive and B is proper, the ratio P/b is strictly increasing
in each b_m while the others are positive. Its full value is
60/12=5. Thus 5b>P, so the integer slack
60b−12P=12(5b−P)≥12.

Write s_m=r mod m. The prefix of length r contains floor(r/m)
full cycles and at most min(b_m,s_m) occurrences of the selected
residues in the remainder. Consequently

    m C_B(r) ≤ r b_m + m min(b_m,s_m) − s_m b_m.

The excess on the right is bounded above by
s_m(m−s_m)≤floor(m²/4). Summing m=3,4,5 gives

    12 C_B(r) − r b ≤ 2+4+6 = 12.

Together the complete-period slack absorbs the entire remainder deficit:

    K b − 12 C_B(K)
      = q(60b−12P) + r b − 12 C_B(r) ≥ 0.

For full B equality holds, since every message belongs to the closure.
Thus every nonempty ratio is at least 4/K, and this is attained
by full B. The exact classification in §4 therefore holds at **all**
positive integer K, not a bounded search claim.

### 4.3 General weighted eventual uniform optimality

The same argument works for a finite family of at least two pairwise
coprime moduli m_i≥2 with strictly positive singleton probabilities p_i.
Put N=∏m_i, M=Σp_i m_i, b=Σp_i b_i, P=∏b_i.
The full-period slack H_B=N b−M P is strictly positive for every
nonempty proper bucket set with all b_i>0, because P/b is strictly
increasing in each b_i (holding others fixed) up to N/M.
The same remainder counting inequality, weighted by p_i, yields

    M C_B(r) − r b ≤ D = Σ_i p_i floor(m_i²/4).

Hence uniform prior is optimal at K=Nq+r whenever
q min_(B proper, all b_i>0) H_B ≥ D. This is a finite explicit
sufficient threshold, not claimed minimal; the full B equals M/K.
Zero-weight channels may be omitted before applying the theorem.

## 5. Verification and scope

Independent mathematical reviews checked the finite min-cut/layer-cake
proof, exact MMM library definitions, visible-mask scope and the
all-range period argument. Independent integer Edmonds–Karp replay
verified all K=1..180 and a separate implementation checked all
245,700 bucket cases K=1..60; 3,254 positive proper bucket sets
and all 60 remainders check the analytical period slack (minimum
84 in the literal model, although the proof only needs 12).
The companion exact replay independently checks 245,700 bucket
cases, 60 flow certificates, 3,254 positive proper slacks and
195,300 remainder panels. Its output records explicit rational
decoder allocations; no numerical optimization tolerance is used.

The general max-flow theorem and the analytical all-K extension
are written mathematical proofs. The native core connects the
actual deterministic FiniteFibreMinimax fibre to the stochastic
subset upper certificate and nonnegative allocation fill, and
checks the three literal optimality certificates against the
actual residueWord definition. The full max-flow/min-cut
quantitative theorem and all-range optimality theorem are
not asserted as wholly Lean-verified. This adds a decision-theory
connection between the exact sexagenary arithmetic and stochastic
observation families without modifying the previously established
deterministic minimum-distance and unique-decoding threshold.
No external priority claim.

## 追加锚（本行以下为增补区）
