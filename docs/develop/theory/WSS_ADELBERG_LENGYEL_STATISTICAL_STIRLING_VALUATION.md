# Jan 1 — Adelberg–Lengyel statistical 2-adic Stirling-II conjecture: proved with bounded exceptions

## Exact public problem
Arnold Adelberg & Tamás Lengyel, *New results on the p-adic valuation of Stirling numbers*, arXiv:2111.08766v1 (16 November 2021), §3.4 Conjecture 3.1, p.24, equation (3.6). https://arxiv.org/pdf/2111.08766 . Published INTEGERS 22 (2022), #A82, §3.4 Conjecture 2, printed p.22, identical eq. (3.6): https://math.colgate.edu/~integers/w82/w82.pdf . For every fixed positive integer c, as h→∞ the proportion of k with 0≤k≤n=c2^h satisfying
ν₂(S(n,k)) = σ₂(k)−σ₂(c)+ν₂ binom(2n−k,n)
tends to 1 (S Stirling second kind, σ₂ binary digit count; convention ν₂(0)=∞). Their Theorem 3.1 (published Theorem 12) proves this only on about half the row, a≤2^{h−1}. The conjecture still appears as open in MathDB https://mathdb.com/p/352654/the-statistical-valuation-conjecture-for-stirling-numbers (0 solutions listed). Our stronger theorem gives a constant number of exceptions uniformly in h.

## Strong theorem
Fix integers c≥1 and h≥0 and let n=c2^h. For 1≤k≤n put N=n−k=t2^h+B with integers 0≤t≤c−1, 0≤B<2^h, and V=ν₂ binom(c+t,c). If B≥2V then
ν₂(S(n,k)) = σ₂(k)−σ₂(c)+V
= σ₂(k)−σ₂(c)+ν₂ binom(2n−k,n).
Thus the number of exceptional positive k is at most
E(c)=2∑_{t=0}^{c−1} ν₂ binom(c+t,c),
independent of h. In particular the conjecture holds, with convergence error O_c(2^{-h}). The sole excluded k=0 has S(n,0)=0, hence infinite valuation; its omission costs at most one from the source's inclusive index range. For c a power of 2, E(c)=0 and all positive k work, including n=1.

## Self-contained proof of exact coefficient expansion
Work over Q[[y]]. The standard exponential generating identity is S(n,k) = (n!/k!) [x^n](exp x − 1)^k; follows, for example, by expanding k! S(n,k)=∑_{j=0}^k (-1)^{k-j} binom(k,j) j^n. For n≥k≥1 substitute y=exp x−1 in the formal residue [x^n](exp x−1)^k=Res_x ((exp x−1)^k x^{-n-1} dx). Since x=log(1+y) and dx=dy/(1+y) (the linear coefficient is one, so formal residue substitution is valid), the result is
S(n,k) = n!/k! [y^N] (log(1+y)/y)^(-n-1) (1+y)^(-1).
This is also an independent derivation of the type of partition expansion used in the primary source; no opaque Bernoulli valuation formula is assumed.

Write log(1+y)/y=1+∑_{j≥1}(-1)^j y^j/(j+1). Expand the negative integral power by binomial theorem and expand the last factor (1+y)^(-1). Every finite index vector u=(u₁,…,u_N)∈N^N with weight w=∑j u_j ≤ N appears exactly once, through d=∑u_j. Its rational signed term is
q_u = (-1)^{N+d} binom(n+d,d) multinomial(d;u₁,…,u_N) / ∏_{j≥1}(j+1)^{u_j}.
Indeed the negative-power binomial contributes sign (-1)^d, product of log terms (-1)^w, and last factor (-1)^{N-w}, so the combined sign is (-1)^{N+d}. The empty vector at N=0 is allowed: d=w=0, q=1.

The unique leading candidate u*= (N,0,…), or empty at N=0, has d=w=N, multinomial 1 and q_{u*}=binom(n+N,n)/2^N.

## Exact dyadic dominance
Set T=t2^h. For any d with T≤d≤N<T+2^h, write d=t2^h+b where 0≤b≤B. Since n=c2^h, binary digit decomposition gives
ν₂ binom(n+d,n)=σ₂(n)+σ₂(d)−σ₂(n+d)
=σ₂(c)+σ₂(t)+σ₂(b)−σ₂(c+t)−σ₂(b)=V.
This is exact; no assumption about individual carry chains is needed beyond no carry from the h low zeros of n. In particular q_{u*} has valuation V−N.

For any partition u let D=∑u_j ν₂(j+1). For j≥1 we have ν₂(j+1)≤j, strictly for j≥2 (2^j > j+1). Thus D≤w≤N; equality D=N iff all occupied indices have j=1 and w=N, i.e. u=u*. The integer multinomial coefficient has nonnegative valuation. If T≤d≤N then ν₂(q_u)≥V−D>V−N for every u≠u*. This includes d=N; in that case w≥d=N and w≤N imply u=u* anyway.

If d<T, first observe 2ν₂(j+1)≤j+1 for every j≥1: if r=ν₂(j+1) then 2r≤2^r≤j+1 for r≥1, and r=0 trivial. Sum with multiplicities: 2D≤w+d≤N+d, hence 2(N−D)≥N−d. As d<T, N−d>B. Under B≥2V this implies N−D>V. The remaining binomial and multinomial valuations are nonnegative, therefore ν₂(q_u)≥−D>V−N. If T=0 this branch is empty. At N=0 there is only the single term, valuation 0, and the theorem holds directly.

Consequently the finite coefficient sum has one strictly least 2-adic valuation V−N, so cannot cancel. Legendre's factorial formula gives
ν₂(n!/k!) = (n−σ₂(n))−(k−σ₂(k)) = N+σ₂(k)−σ₂(c).
Adding the coefficient valuation proves the desired identity, including the term ν₂ binom(2n−k,n)=V.

## Counting the complement
For 1≤k≤n the map k↦N=n−k is a bijection to 0,…,n−1; each quotient t=0,…,c−1 occurs in a block of length 2^h. In its block the sufficient condition excludes at most min(2^h,2V), hence at most 2V indices. The total number of failures of the exact identity is at most E(c). k=0 has S(n,0)=0 for n≥1 and so is not in the equality set under ν₂(0)=∞; there are n positive candidates. The displayed ratio in the source is therefore between 1−E(c)/(c2^h) and 1. Taking h→∞ proves its exact statistical assertion. This does not claim that every excluded cell fails; many still satisfy the identity, and genuine exceptions exist. In fact V is the number of binary carries of c+t, so V≤⌈log₂(2c)⌉ and E(c)≤2c⌈log₂(2c)⌉. Thus the same explicit bound gives convergence along any c=c(h) satisfying log₂ c=o(2^h); this is a corollary of the single original conjecture, not a separate result. Conjecture 3.2 (published C3), involving S(c2^h+2,b2^h+a), is separate and not solved by this proof.

## Repository-first and bounded priority search
Exact org issue search "2111.08766" gave only unrelated central Stirling square-divisibility #22943; both author surnames + conjecture, statistical valuation, no relevant issue. Org PR exact ID, surnames, and statistical valuation returned empty (all states). Core dev actual supplier D5/S1/Recurrence/Parity/CentralStirlingOddSquareDivisibility.lean blob bac04b269a6a5ec6c04ef86597254db4fdddb012 uses Nat.stirlingSecond and existing StirlingPowerFactorialPrimePeriod.stirling2_inclusion_exclusion, distinct odd central square-divisibility #22943. D5/S3/Combinatorics/BinomialBases/HussainA402341CentralCoefficientValuation.lean blob 8ab410e26d1b78d8fd55cd386c18def759700f83 exposes actual Mathlib digit/factorial/carry proof pattern (private helpers), distinct geometric-power central coefficient problem. Search code for Stirling and valuation only uncovered unrelated results. All inspected read-only. This is a fresh mathematical result WSS-adjacent via exact prime valuation and carry structural arithmetic, not a WSS nonexistence or density claim.

Targeted public searches for exact title/arXiv ID, author names, C3.1/C2, statistical valuation conjecture, 2022--2026, alphaXiv, aiXiv, Hexagon, IsItSolved yielded no corresponding proof. Published final retains C2. Author Lengyel's own reprints https://sites.oxy.edu/lengyel/morepapers.html now includes 2023 2-sected sums and 2022 original, no resolution. Their later primary 2025 paper *New Results on the 2-Adic Valuation of the Central Stirling Numbers S(2k,k)* DOI 10.1080/00150517.2025.2491983 investigates central k and valuations 0..3 plus 3-central cases; author-uploaded 2024 manuscript https://www.researchgate.net/publication/382731171_NEW_RESULTS_ON_THE_2-ADIC_VALUATION_OF_THE_CENTRAL_STIRLING_NUMBERS_S2K_K §5 has different two conjectures, no statistical result, and cites original 2022 paper. MathDB problem expressly unresolved (zero listed solutions), bounded screen only, not absolute global priority.

## Exact replay
Companion `experiments/adelberg-lengyel-statistical-stirling/replay.py` pure Python stdlib, executed untouched read-only stdin EXIT 0:
{'actual_errors': 14427, 'beyond_old_half_cells': 159038, 'dominance_term_checks': 126999, 'guaranteed_cells': 352734, 'modular_cells': 405472, 'partition_identity_cases': 713, 'partition_terms': 435925, 'rows': 511, 'unguaranteed_cells': 52738} max_bound 630 max_actual_errors 112 max_v 25.
Exact Fraction expansion checked against independent Stirling recurrence for n≤42 and N≤22 (including N=0 and k≥1); dominance checks all terms in the guaranteed panels, with complete partition enumeration. Larger independent modulo 2^64 recurrence across c≤64, h≤12, n≤4096 verifies exact valuation since all observed max v=25 and predicted v<64, checks carry identity and E(c) bound. Beyond-old-half counts B<2^{h−1}, which previously lay outside a≤2^{h−1}; includes some other previously known special-case rows, not a novelty count. All conditions include h=0. This is supplementary independent exact replay, not the proof of the unbounded claim. Independent mathematical and priority audit verified the primary original statement, residue expansion and unique 2-adic dominance. Untouched exact replay passed separately. Full written proof plus exact replay, not a native Lean claim.
